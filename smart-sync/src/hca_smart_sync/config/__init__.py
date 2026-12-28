"""Configuration management for HCA Ingest Tools."""

from typing import Optional

from pydantic import BaseModel, Field, ConfigDict
from pydantic_settings import BaseSettings


class AWSConfig(BaseModel):
    """AWS configuration settings."""
    
    profile: Optional[str] = Field(default=None, description="AWS profile name")
    region: str = Field(default="us-east-1", description="AWS region")


class S3Config(BaseModel):
    """S3-specific configuration."""
    
    bucket_name: Optional[str] = Field(default=None, description="Default S3 bucket name")
    use_transfer_acceleration: bool = Field(default=True, description="Use S3 transfer acceleration")


class Config(BaseSettings):
    """Main configuration class for HCA Ingest Tools."""
    
    # AWS Configuration
    aws: AWSConfig = Field(default_factory=AWSConfig, description="AWS configuration")
    s3: S3Config = Field(default_factory=S3Config, description="S3 configuration")
    
    model_config = ConfigDict(
        env_prefix="HCA_",
        env_nested_delimiter="__",
        case_sensitive=False
    )
