from requests_oauthlib import OAuth1Session


class SuiteTalk:
    def __init__(
        self, account_id, consumer_key, consumer_secret, token_id, token_secret
    ):
        self.account_id = account_id
        self.oauth = OAuth1Session(
            client_key=consumer_key,
            client_secret=consumer_secret,
            resource_owner_key=token_id,
            resource_owner_secret=token_secret,
            signature_method="HMAC-SHA256",
            realm=account_id,
        )

    def get_saved_search_result(self, id: int) -> list[dict]:
        response = self.oauth.get(
            f"https://{self.account_id}.suitetalk.api.netsuite.com/services/rest/query/v1/savedsearch/{id}/result",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Prefer": "transient",
            },
        )

        if response.status_code != 200:
            print("[suitetalk]", response.text)
        response.raise_for_status()
        data = response.json()
        return data

    def query(self, sql):
        print("[suitetalk] running query", sql)
        url = f"https://{self.account_id}.suitetalk.api.netsuite.com/services/rest/query/v1/suiteql"
        print("[suitetalk] POST " + url)
        response = self.oauth.post(
            url,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Prefer": "transient",
            },
            json={"q": sql},
        )
        print("[suitetalk] got response")

        if response.status_code != 200:
            print("[suitetalk]", response.text)
        response.raise_for_status()
        data = response.json()
        items = data["items"]
        print("[suitetalk] # items:", len(items))
        return items

    def get_table_rows(self, tablename):
        return self.query(f"SELECT * FROM {tablename}")
