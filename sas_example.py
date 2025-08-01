#!/usr/bin/env python3
"""
Simple Azure Blob Storage SAS (Shared Access Signature) Example

This script demonstrates how to:
1. Create a SAS token for a blob container
2. Upload a file using the SAS token

Prerequisites:
- Azure Storage Account
- Container created in the storage account
- Storage account  key
"""

import os
from datetime import datetime, timedelta, timezone
from azure.storage.blob import BlobServiceClient, generate_blob_sas, BlobSasPermissions
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Debug: Check if .env file exists and what load_dotenv returns
import os.path
env_file_exists = os.path.exists('.env')
print(f"Debug - .env file exists: {env_file_exists}")

# Configuration - These values are loaded from the .env file
STORAGE_ACCOUNT_NAME = os.getenv("STORAGE_ACCOUNT_NAME")
STORAGE_ACCOUNT_KEY = os.getenv("STORAGE_ACCOUNT_KEY") 
CONTAINER_NAME = os.getenv("CONTAINER_NAME")
BLOB_NAME = "example_file.txt"

# Alternative: Use connection string instead of account name + key
# CONNECTION_STRING = os.getenv("CONNECTION_STRING")

def create_sas_token(account_name, account_key, container_name, blob_name):
    """
    Create a SAS token for a specific blob with read/write permissions
    """
    # Set expiration time (24 hours from now)
    expiry_time = datetime.now(timezone.utc) + timedelta(hours=24)
    
    # Define permissions (read, write, create)
    permissions = BlobSasPermissions(read=True, write=True, create=True)
    
    # Generate the SAS token
    sas_token = generate_blob_sas(
        account_name=account_name,
        container_name=container_name,
        blob_name=blob_name,
        account_key=account_key,
        permission=permissions,
        expiry=expiry_time
    )
    
    return sas_token

def upload_file_with_sas(storage_account_name, container_name, blob_name, sas_token, file_content):
    """
    Upload a file to Azure Blob Storage using SAS token
    """
    # Construct the blob URL with SAS token
    blob_url = f"https://{storage_account_name}.blob.core.windows.net/{container_name}/{blob_name}?{sas_token}"
    
    # Create a BlobClient directly with SAS URL
    from azure.storage.blob import BlobClient
    blob_client = BlobClient.from_blob_url(blob_url)
    
    try:
        # Upload the file content
        blob_client.upload_blob(file_content, overwrite=True)
        print(f"✅ Successfully uploaded '{blob_name}' to container '{container_name}'")
        print(f"📍 Blob URL: https://{storage_account_name}.blob.core.windows.net/{container_name}/{blob_name}")
        
    except Exception as e:
        print(f"❌ Error uploading file: {str(e)}")
        print(f"💡 Make sure the container '{container_name}' exists in your storage account")
        print(f"💡 The SAS token was created successfully, so the issue might be:")
        print(f"   - Container doesn't exist")
        print(f"   - Container access level restrictions")
        print(f"   - Network/firewall restrictions")

def main():
    """
    Main function demonstrating SAS usage
    """
    print("🔐 Azure Blob Storage SAS Example")
    print("=" * 40)
    
    # Check if required configuration is provided
    if not STORAGE_ACCOUNT_NAME or not STORAGE_ACCOUNT_KEY or not CONTAINER_NAME:
        print("⚠️  Please update the .env file with your actual Azure Storage details.")
        print("\nRequired environment variables:")
        print("- STORAGE_ACCOUNT_NAME: Your Azure Storage Account name")
        print("- STORAGE_ACCOUNT_KEY: Your Azure Storage Account key")
        print("- CONTAINER_NAME: Name of the container (must exist)")
        print("\nMake sure the .env file exists and contains these values.")
        return
    
    try:
        # Step 1: Create SAS token
        print("🔑 Creating SAS token...")
        sas_token = create_sas_token(
            STORAGE_ACCOUNT_NAME, 
            STORAGE_ACCOUNT_KEY, 
            CONTAINER_NAME, 
            BLOB_NAME
        )
        print(f"✅ SAS token created successfully!")
        print(f"🔗 SAS Token: {sas_token[:50]}...")  # Only show first 50 chars for security
        
        # Step 2: Create sample file content
        sample_content = f"""Hello from Azure Blob Storage SAS Example!
        
This file was uploaded on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Using a Shared Access Signature (SAS) token.

SAS tokens provide secure, time-limited access to Azure Storage resources
without exposing your storage account keys.
"""
        
        # Step 3: Upload file using SAS token
        print(f"\n📤 Uploading file '{BLOB_NAME}'...")
        upload_file_with_sas(
            STORAGE_ACCOUNT_NAME,
            CONTAINER_NAME,
            BLOB_NAME,
            sas_token,
            sample_content
        )
        
        # Step 4: Show the full SAS URL
        full_sas_url = f"https://{STORAGE_ACCOUNT_NAME}.blob.core.windows.net/{CONTAINER_NAME}/{BLOB_NAME}?{sas_token}"
        print(f"\n🌐 Full SAS URL (valid for 24 hours):")
        print(f"   {full_sas_url}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
