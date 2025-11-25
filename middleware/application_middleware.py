"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""
import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware



# Middleware: Decrypt Token Middleware
# Slug: decrypt_token_middleware
async def decrypt_token_middleware_middleware(request: Request) -> Dict[str, Any]:
    """
    Decrypt Token Middleware
    Generated from middleware ID: mid_efb0162f21ed49ac8ed7fb9f91821418
    """
    try:
        Authorization:Bearer <token> = request.headers.get('Authorization')

        import os
        import jwt
        from typing import Optional
        from fastapi import FastAPI, Request
        from starlette.middleware.base import BaseHTTPMiddleware
        from loguru import logger
        from sqlalchemy import text
        
        DECRYPTION_KEY_ID = os.getenv("DECRYPTION_KEY_ID", "")  # placeholder (unused for now)
        DECRYPTION_STRING = os.getenv("DECRYPTION_STRING", "")
        TABLE_NAME = os.getenv("TABLE_NAME", "{{TABLE_NAME}}")
        COLUMN_NAME = os.getenv("COLUMN_NAME", "{{COLUMN_NAME}}")
        ALGORITHM = os.getenv("DECRYPT_ALGORITHM", "HS256")
        KEY_NAME = os.getenv("KEY_NAME", "{{KEY_NAME}}")
        
        class DecryptTokenMiddleware(BaseHTTPMiddleware):
            async def dispatch(self, request: Request, call_next):
                try:
                    auth_header: Optional[str] = request.headers.get("Authorization")
                    if not auth_header or not auth_header.startswith("Bearer "):
                        return await call_next(request)
                    token = auth_header.split(" ", 1)[1].strip()
        
                    # Use provided string secret for decoding
                    secret_value: Optional[str] = DECRYPTION_STRING or None
                    if not secret_value:
                        logger.warning("DecryptTokenMiddleware: DECRYPTION_STRING is empty; skipping decode")
                        return await call_next(request)
        
                    try:
                        decoded_payload = jwt.decode(
                            token,
                            secret_value,
                            algorithms=[ALGORITHM],
                        )
                        setattr(request.state, "decoded_token", decoded_payload)
                        try:
                            if KEY_NAME:
                                key_val = decoded_payload.get(KEY_NAME)
                                setattr(request.state, "decoded_key_name", KEY_NAME)
                                setattr(request.state, "decoded_key_value", key_val)
        
                                # Fetch a record where COLUMN_NAME equals the decoded claim value
                                if key_val is not None:
                                    session_factory = request.app.container.session_factory
                                    async with session_factory() as session:
                                        stmt2 = text(f"SELECT * FROM {TABLE_NAME} WHERE {COLUMN_NAME} = :val LIMIT 1")
                                        result2 = await session.execute(stmt2, {"val": str(key_val)})
                                        row2 = result2.mappings().first()
                                        if row2:
                                            setattr(request.state, "matched_record", dict(row2))
                        except Exception:
                            pass
                    except jwt.ExpiredSignatureError:
                        logger.warning("DecryptTokenMiddleware: token expired")
                    except jwt.InvalidTokenError:
                        logger.warning("DecryptTokenMiddleware: invalid token")
                except Exception as e:
                    logger.exception(e)
                return await call_next(request)
        
        app.add_middleware(DecryptTokenMiddleware)

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_afdfe75bb0a746b5add9ec494a846285
    """
    try:
        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """
        
            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = os.getenv("CORS_EXPOSED_HEADERS", "").split(",") if os.getenv("CORS_EXPOSED_HEADERS") else []
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))
        
            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )
        
            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")



# Middleware Group Dependency Functions

async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}
    
    # Execute cors_middleware
    middleware_result = await cors_middleware_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)
    
    # Execute decrypt_token_middleware
    middleware_result = await decrypt_token_middleware_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)
    

    return result

