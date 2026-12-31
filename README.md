# suitetalk
Unofficial Client for Oracle NetSuite SuiteTalk REST API

## install
```
pip install suitetalk
```

## basic usage
```py
from suitetalk import SuiteTalk

suitetalk = SuiteTalk(
    account_id="########",
    consumer_key="...",
    consumer_secret="...",
    token_id="...",
    token_secret="..."
)

rows = suitetalk.query("SELECT * FROM [TABLE_NAME]")
# [ {...}, {...}, {...} ]
```

## questions
Post an issue [here](https://github.com/gocarta/suitetalk/issues). 
