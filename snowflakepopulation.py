import requests
import json
import snowflake.connector

API_URL = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Traffic_Accidents_2/FeatureServer/0/query"

params = {
    "where": "1=1",
    "outFields": "*",
    "f": "json",
    "resultOffset": 0,
    "resultRecordCount": 1000
}

response = requests.get(API_URL, params=params)
data = response.json()

with open("traffic.json", "w") as f:
    json.dump(data, f)

conn = snowflake.connector.connect(
    account = "PKPQVKN-QS92189"
    user = "MOKUMAR50324"
    authenticator = "externalbrowser"
    role = "ACCOUNTADMIN"
    warehouse = "INGEST_WH"
    database = "NASHVILLE_DB"
    schema = "PUBLIC"
)

cur = conn.cursor()
cur.execute("PUT file://traffic.json @API_STAGE AUTO_COMPRESS=TRUE")
cur.close()
conn.close()
