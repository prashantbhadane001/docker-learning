"""Local-only helper for a ChatGPT conversations.json export. No network calls."""
from pathlib import Path
import json,sys,re
if len(sys.argv)<2:
    sys.exit('python import-chat.py path/to/conversations.json [conversation-id]')
entries=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
if len(sys.argv)==2:
    for e in entries:
        if 'docker' in e.get('title','').lower():
            print(e.get('id') or e.get('conversation_id'),e['title'])
    sys.exit()
e=next(x for x in entries if (x.get('id') or x.get('conversation_id'))==sys.argv[2])
out=Path(__file__).resolve().parents[1]/'private-transcript'
out.mkdir(exist_ok=True)
node=e['current_node']
messages=[]
while node:
    item=e['mapping'][node]
    m=item.get('message') or {}
    author=m.get('author',{}).get('role')
    if author in ('user','assistant') and m.get('recipient','all')=='all' and not m.get('metadata',{}).get('is_visually_hidden_from_conversation'):
        parts=m['content'].get('parts',[])
        body='\n'.join(p if isinstance(p,str) else '[Non-text content requires manual review]' for p in parts)
        if body.strip():messages.append((author,body))
    node=item.get('parent')
for i,(role,body) in enumerate(reversed(messages),1):
    with (out/f'{i:04}-{role}.md').open('x',encoding='utf-8') as f:
        f.write(body)
print('Local messages extracted:',len(messages),'Review for secrets before copying anything into the course.')
