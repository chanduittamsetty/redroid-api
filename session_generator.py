import tls_client
import json
import logging
from typing import Optional, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class SessionGenerator:
    def __init__(self):
        self.sessions = []
        
    def generate(
        self, 
        url: str, 
        user_agent: Optional[str] = None,
        extra_headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Generate a session by making a request through tls-client
        Returns session data including cookies, headers, and response info
        """
        try:
            # Create TLS client session
            session = tls_client.Session(
                client_identifier="chrome_120",
                random_tls_extension_order=True
            )
            
            # Build headers
            headers = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Accept-Encoding": "gzip, deflate, br",
                "DNT": "1",
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "Sec-Fetch-Dest": "document",
                "Sec-Fetch-Mode": "navigate",
                "Sec-Fetch-Site": "none",
                "Cache-Control": "max-age=0"
            }
            
            if user_agent:
                headers["User-Agent"] = user_agent
            
            if extra_headers:
                headers.update(extra_headers)
            
            logger.info(f"Making request to {url}")
            
            # Make request
            response = session.get(url, headers=headers)
            
            # Extract session data
            session_data = {
                "timestamp": datetime.utcnow().isoformat(),
                "url": url,
                "status_code": response.status_code,
                "cookies": dict(response.cookies),
                "headers": dict(response.headers),
                "request_headers": headers,
                "tls_version": getattr(response, "tls_version", None),
                "cipher_suite": getattr(response, "cipher_suite", None),
                "response_size": len(response.content),
                "response_preview": response.text[:500] if response.text else None
            }
            
            logger.info(f"Session generated successfully. Status: {response.status_code}")
            
            self.sessions.append(session_data)
            
            return session_data
            
        except Exception as e:
            logger.error(f"Failed to generate session: {str(e)}")
            raise Exception(f"Session generation failed: {str(e)}")
    
    def get_sessions(self) -> list:
        """Get all generated sessions"""
        return self.sessions
    
    def clear_sessions(self):
        """Clear session history"""
        self.sessions = []
        logger.info("Session history cleared")

