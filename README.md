# secrets-manager-cli
A tool that integrates with a cloud-native secret store (e.g., AWS Secrets Manager) and provides a command-line utility for developers to easily retrieve and inject secrets (API keys, database credentials) into their local and CI/CD environments. This removes the anti-pattern of hard-coding credentials and strengthens security.

## Setup
```
cd secrets-manager-cli
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install typer boto3 python-dotenv
```

## File Structure
secrets-manager-cli/
├── cli.py
├── core/
│   ├── aws_adapter.py
│   ├── utils.py
└── requirements.txt
