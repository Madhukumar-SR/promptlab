import json

def score(output,expected,mode):
    if mode=='exact':return int(output.strip().casefold()==expected.strip().casefold())
    if mode=='contains':return int(expected.strip().casefold() in output.casefold())
    if mode=='json':
        try:return int(json.loads(output)==json.loads(expected))
        except (ValueError,TypeError):return 0
    raise ValueError('Unknown evaluation mode')
