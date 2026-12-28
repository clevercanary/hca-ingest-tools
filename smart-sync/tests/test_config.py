"""Tests for HCA Ingest Tools configuration."""

from hca_smart_sync.config import Config, AWSConfig, S3Config


class TestConfig:
    """Test configuration management."""
    
    def test_config_creation(self):
        """Test basic configuration creation."""
        config = Config()
        
        assert config.aws is not None
        assert config.s3 is not None
    
    def test_aws_config_defaults(self):
        """Test AWS configuration defaults."""
        aws_config = AWSConfig()
        
        assert aws_config.profile is None
        assert aws_config.region == "us-east-1"
    
    def test_s3_config_defaults(self):
        """Test S3 configuration defaults."""
        s3_config = S3Config()
        
        assert s3_config.bucket_name is None
        assert s3_config.use_transfer_acceleration is True
    
    def test_config_reads_environment_variables(self, monkeypatch):
        """Test that Config reads its settings from HCA_ environment variables."""
        monkeypatch.setenv("HCA_AWS__PROFILE", "test-profile")
        monkeypatch.setenv("HCA_AWS__REGION", "us-west-2")
        monkeypatch.setenv("HCA_S3__BUCKET_NAME", "test-bucket")
        
        config = Config()
        
        assert config.aws.profile == "test-profile"
        assert config.aws.region == "us-west-2"
        assert config.s3.bucket_name == "test-bucket"
