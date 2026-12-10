# DeepDetect AI - Flaw 2

## Project Overview
Secure Programming Group Project (TN3133).

This project demonstrates Broken Object Level Authorization (BOLA), also known as Insecure Direct Object Reference (IDOR), in the DeepDetect AI forensic report endpoint.

## Vulnerability
The vulnerable implementation retrieves forensic reports without verifying the user's ownership, tenant or access permissions.

## Mitigation
The secure implementation enforces server-side object-level authorization by verifying tenant membership, ownership and assigned permissions.

This applies the Complete Mediation principle.

## Project Files
- vulnerable.py - Vulnerable implementation
- secure.py - Secure refactored implementation
- requirements.txt - Required Python dependencies

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the vulnerable implementation:

```bash
python vulnerable.py
```

Stop the server using Ctrl+C before running the secure implementation:

```bash
python secure.py
```

## Expected Results

| Scenario | Vulnerable | Secure |
|---|---|---|
| Authorized report access | 200 OK | 200 OK |
| Unauthorized report access | 200 OK | 403 Forbidden |
| Non-existent report | 404 Not Found | 404 Not Found |

## Disclaimer
This project is intended for educational purposes only. Both implementations use dummy data and simulated authentication in a local environment.
