src=open('/home/claude/src/einwilligung.html').read()
R=[
('<title>Einwilligung &amp; Aufklärung · Tea-Rex Tattoo</title>','<title>Einwilligung &amp; Aufklärung (digital) · Tea-Rex Tattoo</title>'),
('<!-- Vorlage für das Einwilligungsformular (A4, zum Ausdrucken). Nicht auf der Website verlinkt. -->','<!-- Digitale Variante (ausfüllbares PDF zum Verschicken). Wird aus einwilligung.html erzeugt. Nicht auf der Website verlinkt. -->'),
('<p>Schön, dass du da bist! Bitte füll diesen Bogen vor dem Stechen in Ruhe und ehrlich aus. Deine Angaben bleiben unter uns.</p>',
 '<p>Schön, dass du da bist! Bitte füll das Formular vor deinem Termin in Ruhe und ehrlich aus, unterschreib es und schick es mir per E-Mail zurück. Hat sich bis zum Termin etwas geändert, sag es mir einfach vor Ort.</p>'),
('Ausweisart: ______________________','Ausweisart: <span class="iline" data-name="Ausweisart" style="width:42mm"></span>'),
('<i>(wird von mir ausgefüllt)</i>','<i>(mache ich beim Termin)</i>'),
('Preis: ____________ €','Preis: <span class="iline" data-name="Preis" style="width:20mm"></span> €'),
('<div class="adr">Name: _______________________________</div>','<div class="adr">Einwilligung &amp; Aufklärung</div>'),
('Ich bin mindestens 18 Jahre alt und habe meinen Ausweis vorgezeigt.','Ich bin mindestens 18 Jahre alt und zeige beim Termin meinen Ausweis vor.'),
('Ich stehe nicht unter Alkohol- oder Drogeneinfluss.','Zum Termin komme ich ohne Alkohol- oder Drogeneinfluss.'),
('Ich habe die Nachsorge-Anleitung erhalten und halte mich daran.','Ich bekomme nach dem Termin die Nachsorge-Anleitung und halte mich daran.'),
('<li><b>Nur auf diesem Papierbogen:</b> deine Gesundheitsangaben. Der Bogen wird verschlossen aufbewahrt und nicht digitalisiert.</li>',
 '<li><b>Nur in diesem Formular:</b> deine Gesundheitsangaben. Du schickst es mir per E-Mail. Ich speichere es offline auf einem geschützten Gerät, nicht in der Kundenliste, und lösche die E-Mail danach.</li>'),
('Danach lösche ich die Daten und vernichte den Bogen.','Danach lösche ich die Daten und das Formular.'),
('dass meine Gesundheitsangaben auf diesem Bogen gespeichert werden (Art. 9 Abs. 2 a DSGVO).','dass meine Gesundheitsangaben in diesem Formular per E-Mail übermittelt und wie oben beschrieben gespeichert werden (Art. 9 Abs. 2 a DSGVO).'),
('<p>Ich habe alles gelesen, verstanden und bin mit dem Tätowieren einverstanden.</p>',
 '<p>Ich habe alles gelesen, verstanden und bin mit dem Tätowieren einverstanden.</p>\n  <p class="small" style="font-size:7.8pt">Unterschreiben am Handy: in Adobe Acrobat Reader über „Ausfüllen &amp; unterschreiben“, am iPhone über „Markieren“ → „+“ → „Signatur hinzufügen“. Danach das PDF speichern und an mich zurückschicken.</p>'),
('<span>Seite 1 von 2 · bitte umblättern</span>','<span>Seite 1 von 2 · weiter auf Seite 2</span>'),
('</style>','.iline{display:inline-block;height:4.6mm;border-bottom:1.3px solid var(--ink);vertical-align:-1mm}\n</style>'),
]
for a,b in R:
    assert src.count(a)==1,a
    src=src.replace(a,b)
open('/home/claude/src/einwilligung-digital.html','w').write(src)
