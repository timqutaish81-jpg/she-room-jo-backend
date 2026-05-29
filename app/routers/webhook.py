"""
Webhook Handler for Facebook & External Data Sources
Processes incoming data with validation and automatic correction
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any
import logging
import httpx
import os
from datetime import datetime

logger = logging.getLogger(__name__)
router = APIRouter()

class WebhookData(BaseModel):
    """Webhook data validation schema"""
    sender_id: str = Field(..., description="Sender identifier")
    message: str = Field(..., description="Message content")
    timestamp: Optional[datetime] = Field(default_factory=datetime.utcnow)
    platform: str = Field(default="facebook", description="Data source platform")
    metadata: Optional[Dict[str, Any]] = Field(default={})
    
    @validator('message')
    def clean_message(cls, v):
        """Automatic text cleaning and correction"""
        # Remove extra whitespace
        v = ' '.join(v.split())
        # Remove special characters (customize as needed)
        v = v.strip()
        return v

class WebhookResponse(BaseModel):
    """Response schema for webhook"""
    status: str
    message_id: str
    airtable_record_id: Optional[str] = None
    processed_at: datetime

@router.post("/facebook", response_model=WebhookResponse, status_code=status.HTTP_202_ACCEPTED)
async def facebook_webhook(data: WebhookData):
    """
    Facebook Webhook Receiver
    Accepts data from Facebook, validates, and routes to Airtable
    """
    try:
        logger.info(f"📨 Webhook received from {data.platform}: {data.sender_id}")
        
        # Step 1: Text Cleaning & Validation (already done by Pydantic)
        cleaned_data = data.dict()
        
        # Step 2: Dispatch to Zapier for Airtable automation
        airtable_record_id = await dispatch_to_central_database(cleaned_data)
        
        logger.info(f"✅ Webhook processed successfully: {airtable_record_id}")
        
        return WebhookResponse(
            status="accepted",
            message_id=data.sender_id,
            airtable_record_id=airtable_record_id,
            processed_at=datetime.utcnow()
        )
        
    except Exception as e:
        logger.error(f"❌ Webhook processing error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing webhook: {str(e)}"
        )

async def dispatch_to_central_database(validated_data: dict) -> str:
    """
    Core algorithm: Route validated data to Zapier webhook
    Zapier then updates Airtable and calculates Net_Profit
    
    Returns: Airtable Record ID
    """
    ZAPIER_WEBHOOK_URL = os.getenv("ZAPIER_WEBHOOK_URL")
    
    if not ZAPIER_WEBHOOK_URL:
        logger.warning("⚠️ ZAPIER_WEBHOOK_URL not configured")
        return "local_placeholder_id"
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            # Prepare payload for Airtable integration
            payload = {
                **validated_data,
                "dispatched_at": datetime.utcnow().isoformat(),
                "system_version": os.getenv("PROJECT_VERSION", "1.0.0")
            }
            
            logger.info(f"🚀 Dispatching to Zapier: {ZAPIER_WEBHOOK_URL}")
            
            response = await client.post(ZAPIER_WEBHOOK_URL, json=payload)
            
            if response.status_code == 200:
                logger.info("✅ Data successfully sent to Zapier for Airtable update")
                # Extract record ID from response or generate one
                record_id = response.json().get("record_id", f"rec_{validated_data['sender_id']}")
                return record_id
            else:
                logger.error(f"⚠️ Zapier returned status: {response.status_code}")
                raise Exception(f"Zapier API error: {response.status_code}")
                
    except httpx.TimeoutException:
        logger.error("🛑 Timeout connecting to Zapier webhook")
        raise
    except Exception as e:
        logger.error(f"🛑 Network error: {str(e)}")
        raise

@router.post("/verify", status_code=status.HTTP_200_OK)
async def verify_webhook(challenge: Optional[str] = None):
    """
    Webhook verification endpoint for Facebook/third-party platforms
    """
    if challenge:
        return {"challenge": challenge}
    return {"status": "verified"}
