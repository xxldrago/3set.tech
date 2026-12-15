"""Safe small text renderer: paragraphs, bullet lists and simple Markdown tables."""
from html import escape


def table(lines):
    rows = [[cell.strip() for cell in line.strip().strip('|').split('|')] for line in lines]
    width = len(rows[0])
    if len(rows) < 3 or any(len(row) != width for row in rows):
        return '<p>'+escape('\n'.join(lines))+'</p>'
    head = '<thead><tr>'+''.join('<th scope="col">'+escape(c)+'</th>' for c in rows[0])+'</tr></thead>'
    body = '<tbody>'+''.join('<tr>'+''.join('<td>'+escape(c)+'</td>' for c in row)+'</tr>' for row in rows[2:])+'</tbody>'
    return '<div class="table-scroll"><table>'+head+body+'</table></div>'


def text(value):
    if not value.strip():
        return ''
    output = []
    for paragraph in value.split('\n\n'):
        lines = paragraph.splitlines()
        if len(lines) >= 3 and all(line.lstrip().startswith('|') for line in lines):
            output.append(table(lines))
        elif lines and all(line.startswith('- ') for line in lines):
            output.append('<ul>'+''.join('<li>'+escape(line[2:])+'</li>' for line in lines)+'</ul>')
        else:
            output.append('<p>'+escape(paragraph)+'</p>')
    return ''.join(output)


def block(value,navigation):
    links={x['id']:x for x in navigation}
    anchors=''.join('<li><a href="'+escape(links[i]['url'],quote=True)+'">'+escape(links[i]['label'])+'</a></li>' for i in value.get('link_ids',[]))
    heading='<h2>'+escape(value['heading'])+'</h2>' if value['heading'] else ''
    return '<section>'+heading+text(value['text'])+('<ul>'+anchors+'</ul>' if anchors else '')+'</section>'


def markdown(blocks,navigation):
    links={x['id']:x for x in navigation}
    sections=[]
    for value in blocks:
        parts=['## '+value['heading'] if value['heading'] else '',value['text']]
        anchors=[]
        for key in value.get('link_ids',[]):
            link=links[key]
            label=link['label'].replace('\\','\\\\').replace('[','\\[').replace(']','\\]')
            url=link['url'].replace('(','%28').replace(')','%29')
            anchors.append('- ['+label+']('+url+')')
        parts.append('\n'.join(anchors))
        sections.append('\n\n'.join(part for part in parts if part))
    return '\n\n'.join(sections)+'\n'
