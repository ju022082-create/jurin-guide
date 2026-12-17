"""Create the optional self-contained offline HTML viewing copy."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parents[1]
html=(p/'index.html').read_text()
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (p/'style.css').read_text()+'</style>')
raw='['+','.join((p/'data'/f'{c}_history.json').read_text() for c in ['005930','000660','035420','005380'])+']'
html=html.replace('<script src="analysis.js"></script><script src="app.js"></script>', '<script>window.JURIN_EMBEDDED='+raw+';</script><script>'+ (p/'analysis.js').read_text()+'</script><script>'+ (p/'app.js').read_text()+'</script>')
output=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'Jurin_Guide_Preview.html'
output.write_text(html)
print(output)
