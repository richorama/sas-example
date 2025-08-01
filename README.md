# Azure Blob Storage SAS Example

A simple Python script demonstrating how to create and use Shared Access Signatures (SAS) with Azure Blob Storage.

## What this example does

1. **Creates a SAS token** - Generates a time-limited access token for a specific blob
2. **Uploads a file** - Uses the SAS token to upload content to Azure Blob Storage
3. **Provides secure access** - Shows how to access storage without exposing account keys

## Prerequisites

- Azure Storage Account
- A container created in your storage account
- Storage account name and access key

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy the example environment file and update it with your Azure Storage details:
   ```bash
   cp .env .env.local  # Optional: create a local copy
   ```
   
   Edit the `.env` file and replace the placeholder values:
   ```
   STORAGE_ACCOUNT_NAME=your_actual_storage_account_name
   STORAGE_ACCOUNT_KEY=your_actual_storage_account_key
   CONTAINER_NAME=your_container_name
   ```

3. Run the script:
   ```bash
   python sas_example.py
   ```

## How SAS works

- **Shared Access Signatures (SAS)** provide secure, delegated access to resources in your storage account
- **Time-limited** - You can set expiration times
- **Permission-based** - Grant only the permissions needed (read, write, create, delete, etc.)
- **Secure** - No need to share your storage account keys

## Key benefits

- ✅ Secure access without exposing storage keys
- ✅ Time-limited access (expires automatically)
- ✅ Granular permissions (read/write/create/delete)
- ✅ Can be used directly in URLs
- ✅ Perfect for client-side uploads

## Example SAS URL

After running the script, you'll get a URL like:
```
https://youraccount.blob.core.windows.net/container/file.txt?sv=2021-06-08&ss=b&srt=o&sp=rwc&se=2024-12-25T12:00:00Z&st=2024-12-24T12:00:00Z&spr=https&sig=...
```

This URL can be used directly to access the file until the expiration time.
