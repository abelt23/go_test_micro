import hashlib

def generate_request_signature(password: str, request_id: str) -> str:
    """
    Generates the SHA-256 hex signature for Jupiter Merchant API requests.
    
    Args:
        password (str): The merchant's assigned API password.
        request_id (str): Unique request ID for the transaction.
    
    Returns:
        str: SHA-256 hex signature.
    """
    # Concatenate password and request_id
    concatenated = password + request_id
    
    # Compute SHA-256 hash (hex format)
    signature = hashlib.sha256(concatenated.encode()).hexdigest()
    
    return signature

# Example usage
password = "dab6d59b-e86b-4105-bbeb-35fd1b7f1480"  # Provided by Jupiter
request_id = "43809340830"  # Unique for each request

signature = generate_request_signature(password, request_id)
print(f"Request Signature: {signature}")
