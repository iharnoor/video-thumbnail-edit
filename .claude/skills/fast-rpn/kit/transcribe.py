"""Word-level transcript of the source via AssemblyAI. The key comes from $ASSEMBLY_AI_KEY, ~/.zshrc or
~/.config/assemblyai/config.json, and is never printed.
Usage: python3 transcribe.py AUDIO OUT_JSON"""
import json, os, re, sys, time, urllib.request

NAMES = ('ASSEMBLY_AI_KEY', 'ASSEMBLYAI_API_KEY')
BASE = 'https://api.assemblyai.com/v2'


def load_key(home=None):
    home = home or os.path.expanduser('~')
    for n in NAMES:
        if os.environ.get(n):
            return os.environ[n]
    try:
        m = re.search(rf"^\s*(?:export\s+)?(?:{'|'.join(NAMES)})=[\"']?([^\s\"'#]+)", open(f'{home}/.zshrc').read(), re.M)
        if m:
            return m[1]
    except OSError:
        pass
    try:
        return json.load(open(f'{home}/.config/assemblyai/config.json'))['api_key']
    except (OSError, KeyError, ValueError):
        sys.exit('No AssemblyAI key. Set ASSEMBLY_AI_KEY in ~/.zshrc.')


def req(key, path, data=None, ctype='application/json'):
    r = urllib.request.Request(BASE + path, data=data, headers={'authorization': key, 'content-type': ctype})
    return json.load(urllib.request.urlopen(r))


def main(audio, out):
    key = load_key()
    up = req(key, '/upload', open(audio, 'rb').read(), 'application/octet-stream')['upload_url']
    models = os.environ.get('AAI_MODELS', 'universal-3-6-pro-preview,universal-2').split(',')
    tid = req(key, '/transcript', json.dumps({'audio_url': up, 'speech_models': models}).encode())['id']
    while True:
        t = req(key, '/transcript/' + tid)
        if t['status'] in ('completed', 'error'):
            break
        time.sleep(3)
    if t['status'] == 'error':
        sys.exit(t['error'])
    json.dump({'model': t.get('speech_model_used') or t.get('speech_model'), 'text': t['text'],
               'words': [{'w': w['text'], 's': w['start'] / 1000, 'e': w['end'] / 1000} for w in t['words']]}, open(out, 'w'), indent=1)
    print(t['text'])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
