import json, pymupdf
F=json.load(open('/home/claude/fields.json'))
doc=pymupdf.open('/home/claude/out/einwilligung-digital.pdf')
k=0.75
empty={0:['Ausweis geprüft','Black & Grey','bunt','Flash-Motiv','eigenes Motiv','Fotos: Website, Mappe, WhatsApp','Fotos: nur Mappe','Fotos: nein'],
       1:['Bestätigung 18+','Bestätigung Beratung','Bestätigung Motiv','Bestätigung Angaben wahr','Bestätigung Nachsorge','Bestätigung Anzahlung','Einwilligung Kontaktdaten','Einwilligung Gesundheitsdaten']}
ei={0:0,1:0}; used=set(); n=0
ink=(59/255,21/255,52/255)
for f in F:
    pg=doc[f['page']]
    if f['label'].startswith('Unterschrift'): continue
    lab=f['label']
    if f['kind']=='box' and not lab:
        lab=empty[f['page']][ei[f['page']]]; ei[f['page']]+=1
    if lab=='Ausweis geprüft': continue
    lab=lab.replace('Details: ','')
    if '(' in lab: lab=lab.split('(')[0].strip()+(' [Ja]' if lab.endswith('[Ja]') else ' [Nein]' if lab.endswith('[Nein]') else '')
    if f['kind']=='text' and f['label'].startswith('Details'): lab='Details: '+lab
    lab=lab.replace('.','').replace('  ',' ')
    base=lab;i=2
    while lab in used: lab=f'{base} {i}';i+=1
    used.add(lab)
    x,y,w,h=[v*k for v in (f['x'],f['y'],f['w'],f['h'])]
    wd=pymupdf.Widget()
    wd.field_name=lab; wd.field_label=lab
    wd.border_width=0; wd.border_color=None; wd.fill_color=None
    wd.text_color=ink
    if f['kind']=='box':
        p=2
        wd.rect=pymupdf.Rect(x-p,y-p,x+w+p,y+h+p)
        wd.field_type=pymupdf.PDF_WIDGET_TYPE_CHECKBOX
        wd.field_value=False
        wd.button_caption=None
    else:
        top=y+h-15 if f['h']<30 else y+h-16
        if 'Details' in lab: wd.rect=pymupdf.Rect(x+2,y+1,x+w-2,y+h-1)
        else: wd.rect=pymupdf.Rect(x,max(y,top),x+w,y+h-1)
        wd.field_type=pymupdf.PDF_WIDGET_TYPE_TEXT
        wd.text_font='Helv'; wd.text_fontsize=0 if 'Details' in lab else 10
    pg.add_widget(wd); n+=1
doc.save('/home/claude/out/Tea-Rex Einwilligung digital.pdf',garbage=3,deflate=True)
print(n,'Felder')
