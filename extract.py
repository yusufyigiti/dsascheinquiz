import pdfplumber, json
from statistics import median

PDF = 'MultipleChoiceFragen_v2.pdf'
TEAL = (0.161, 0.89, 0.78)

def close(c, target, tol=0.08):
    if not isinstance(c, (list, tuple)) or len(c) != 3:
        return False
    return all(abs(a - b) < tol for a, b in zip(c, target))

def find_x_centroid(page):
    best = None
    for o in page.curves + page.lines + page.rects:
        if close(o.get('non_stroking_color'), TEAL) or close(o.get('stroking_color'), TEAL):
            if o['top'] > 250:
                best = ((o['x0'] + o['x1']) / 2, (o['top'] + o['bottom']) / 2)
    return best

def get_letters(page):
    letters = {}
    for w in page.extract_words():
        t = w['text'].strip()
        if t in ('A', 'B', 'C', 'D') and 250 < w['top'] < 490:
            if t not in letters:
                letters[t] = ((w['x0'] + w['x1']) / 2, (w['top'] + w['bottom']) / 2)
    return letters

def nearest_letter(pt, letters):
    if not pt or not letters:
        return None
    return min(letters.items(), key=lambda kv: (kv[1][0]-pt[0])**2 + (kv[1][1]-pt[1])**2)[0]

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def render_chars(chars):
    """Reconstruct text from chars, marking super/sub-scripts as <sup>/<sub>."""
    chars = [c for c in chars if c['text'] != '']
    if not chars:
        return ''
    # cluster into visual lines by vertical center
    chars.sort(key=lambda c: c['top'])
    lines = []
    for c in chars:
        cy = (c['top'] + c['bottom']) / 2
        placed = False
        for ln in lines:
            tol = 0.55 * ln['maxsize']
            if abs(cy - ln['cy']) < tol:
                ln['chars'].append(c)
                ln['maxsize'] = max(ln['maxsize'], c['size'])
                ln['cy'] = (ln['cy'] * (len(ln['chars'])-1) + cy) / len(ln['chars'])
                placed = True
                break
        if not placed:
            lines.append({'chars': [c], 'maxsize': c['size'], 'cy': cy})
    lines.sort(key=lambda ln: min(ch['top'] for ch in ln['chars']))
    out_lines = []
    for ln in lines:
        cs = sorted(ln['chars'], key=lambda c: c['x0'])
        maxsize = ln['maxsize']
        base = median([c['bottom'] for c in cs if c['size'] >= 0.9 * maxsize])
        parts = []
        state = None  # None | 'sup' | 'sub'
        prev = None
        for c in cs:
            small = c['size'] < 0.85 * maxsize
            shift = base - c['bottom']
            want = None
            if small and shift > 0.12 * maxsize:
                want = 'sup'
            elif small and shift < -0.12 * maxsize:
                want = 'sub'
            if want != state:
                if state:
                    parts.append('</%s>' % state)
                if want:
                    parts.append('<%s>' % want)
                state = want
            # insert a space if there is a visible gap and no explicit space
            if prev is not None:
                gap = c['x0'] - prev['x1']
                if gap > 0.13 * maxsize and c['text'] != ' ' and prev['text'] != ' ':
                    parts.append(' ')
            parts.append(esc(c['text']))
            prev = c
        if state:
            parts.append('</%s>' % state)
        line = ''.join(parts)
        line = ' '.join(line.split())  # collapse runs of spaces
        out_lines.append(line)
    return ' '.join(out_lines).strip()

def extract_question(page):
    cs = [c for c in page.chars if 110 <= c['top'] < 268 and c['x0'] < 895 and c['size'] > 8]
    return render_chars(cs)

def extract_title(page):
    words = [w for w in page.extract_words() if w['top'] < 108 and w['top'] > 30 and w['x0'] < 820]
    words.sort(key=lambda w: (round(w['top']/4), w['x0']))
    toks = []
    for w in words:
        t = w['text']
        if t.isdigit():          # stray slide numbers bleeding into the title
            continue
        if t in ('ɛ',):     # stray epsilon glyphs from diagrams
            continue
        toks.append(t)
    return ' '.join(toks).strip()

def has_figure(page):
    """Detect a diagram/picture: the slide template uses no content-area lines
    and no images, so any of those (or a dense cluster of small curves) means
    a figure the plain text cannot reproduce."""
    def inc(o):
        return 100 < (o['top'] + o['bottom']) / 2 < 470
    lines = sum(1 for o in page.lines if inc(o))
    imgs = sum(1 for o in page.images if inc(o))
    curves = sum(1 for o in page.curves if inc(o) and (o['x1'] - o['x0']) < 700)
    return lines >= 2 or imgs >= 1 or curves > 8

def extract_options(page, letters):
    if len(letters) < 2:
        return {}
    ys = [p[1] for p in letters.values()]
    row_split = (min(ys) + max(ys)) / 2
    two_rows = (max(ys) - min(ys)) > 30
    col_split = page.width / 2
    buckets = {k: [] for k in letters}
    for c in page.chars:
        top = c['top']
        if top < 270 or top > 490 or c['size'] <= 8:
            continue
        cx = (c['x0'] + c['x1']) / 2
        left = cx < col_split
        # skip the big letter glyph inside the box (text starts well to its right)
        if left and c['x0'] < 120:
            continue
        if not left and c['x0'] < 545:
            continue
        topr = (top < row_split) if two_rows else True
        target = None
        for L, (lx, ly) in letters.items():
            if (lx < col_split) == left and ((ly < row_split) if two_rows else True) == topr:
                target = L
                break
        if target is None:
            target = nearest_letter((cx, top), letters)
        if target:
            buckets[target].append(c)
    return {L: render_chars(cs) for L, cs in buckets.items() if cs}

def main():
    pdf = pdfplumber.open(PDF)
    n = len(pdf.pages)
    questions = []
    qid = 0
    p = 2
    while p + 1 < n:
        qpage = pdf.pages[p]
        apage = pdf.pages[p + 1]
        title = extract_title(qpage)
        question = extract_question(qpage)
        letters = get_letters(qpage)
        opts = extract_options(qpage, letters)
        x = find_x_centroid(apage)
        src = apage
        if not x:
            x = find_x_centroid(qpage); src = qpage
        answer = nearest_letter(x, get_letters(src) or letters)
        fig = has_figure(qpage)
        if question and len(opts) >= 2:
            qid += 1
            questions.append({'id': qid, 'page': p + 1, 'category': title,
                              'question': question, 'options': opts, 'answer': answer,
                              'figure': fig})
        p += 2
    json.dump(questions, open('quiz_build/questions.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
    from collections import Counter
    noans = [q['id'] for q in questions if not q['answer']]
    noopt = [q['id'] for q in questions if len(q['options']) < 4]
    print(f"TOTAL: {len(questions)} | no-answer: {len(noans)} {noans} | <4 opts: {len(noopt)} {noopt}")
    print("Answer dist:", dict(Counter(q['answer'] for q in questions)))

main()
