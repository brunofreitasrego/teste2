import markdown2
from xhtml2pdf import pisa
import io

with open("/root/.claude/plans/conversa-md-file-lets-ticklish-meteor.md", "r", encoding="utf-8") as f:
    md_content = f.read()

html_body = markdown2.markdown(md_content, extras=["tables", "fenced-code-blocks"])

html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  @page {{
    size: A4;
    margin: 2cm 2.2cm 2cm 2.2cm;
  }}
  body {{
    font-family: Helvetica, Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.5;
    color: #1a1a1a;
  }}
  h1 {{
    font-size: 18pt;
    color: #1a2744;
    border-bottom: 2px solid #1a2744;
    padding-bottom: 6px;
    margin-top: 0;
  }}
  h2 {{
    font-size: 13pt;
    color: #1a2744;
    border-bottom: 1px solid #cccccc;
    padding-bottom: 4px;
    margin-top: 20px;
  }}
  h3 {{
    font-size: 11pt;
    color: #2c4a8a;
    margin-top: 14px;
  }}
  h4 {{
    font-size: 10pt;
    color: #444;
    margin-top: 10px;
  }}
  p {{
    margin: 6px 0;
  }}
  ul, ol {{
    margin: 6px 0 6px 20px;
    padding: 0;
  }}
  li {{
    margin-bottom: 3px;
  }}
  strong {{
    color: #1a2744;
  }}
  em {{
    color: #555;
  }}
  blockquote {{
    border-left: 3px solid #2c4a8a;
    margin: 8px 0;
    padding: 4px 12px;
    color: #444;
    background: #f5f7fb;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 9pt;
    margin: 10px 0;
  }}
  th {{
    background: #1a2744;
    color: white;
    padding: 5px 8px;
    text-align: left;
    font-weight: bold;
  }}
  td {{
    border: 1px solid #ddd;
    padding: 4px 8px;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{
    background: #f5f7fb;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ccc;
    margin: 14px 0;
  }}
  code {{
    font-family: Courier, monospace;
    font-size: 9pt;
    background: #f0f0f0;
    padding: 1px 3px;
  }}
</style>
</head>
<body>
{html_body}
</body>
</html>"""

output_path = "/home/user/teste2/plano_casamento_bruno_carol.pdf"
with open(output_path, "wb") as pdf_file:
    result = pisa.CreatePDF(io.StringIO(html), dest=pdf_file)

if result.err:
    print(f"Erro ao gerar PDF: {result.err}")
else:
    print(f"PDF gerado com sucesso: {output_path}")
