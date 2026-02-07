import os
from flask import Flask, jsonify
from azure.data.tables import TableServiceClient

app = Flask(__name__)

# Get connection string from environment variable
connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")

# Create Table Service client
table_service = TableServiceClient.from_connection_string(
    conn_str=connection_string
)

# Get table client
table_client = table_service.get_table_client(table_name="ProfileTable")


@app.route("/")
def home():
    return jsonify({
        "message": "Azure Resume API is running"
    })


@app.route("/api/profile")
def profile():
    entity = table_client.get_entity(
        partition_key="profile",
        row_key="1"
    )

    return jsonify({
        "name": entity["name"],
        "role": entity["role"],
        "skills": entity["skills"].split(","),
        "experience": entity["exprience"]
    })


if __name__ == "__main__":
    app.run(debug=True)
