This is a reverse engineed wrapper for [neobrowser](https://neobrowser.ai)'s AI 

# Features:
- Text mode
- Image uploading
- Image generation (just ask the ai to generate images)

# Info

Their signature is just a crc32 hashed version of the payload you're sending + an hardcoded delimiter + the current UNIX timestamp

Lazy ahh

# Usage example

```python
from neoai import NeoAi

if __name__ == "__main__":
    ai = NeoAi()
    response = ai.send_message("Can you code the fastest possible python fibonacci implementation?")
    print(response.pprint())
```

<img src="images/example.png" alt="image" width="100%">