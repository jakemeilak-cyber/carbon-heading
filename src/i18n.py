# Italian, French and German pages. Same facts as the English guides, written for operators in those markets.
# Links inside these pages use ../ so they work from the /it, /fr and /de folders; clean_urls.py turns them into clean addresses.
from pages import add, UPDATED, BASE

LANGS = ['it', 'fr', 'de']
NAMES = {'en': 'English', 'it': 'Italiano', 'fr': 'Français', 'de': 'Deutsch'}

# Equivalent pages across languages, for hreflang
SLUG = {
    'home': {'en': 'index.html', 'it': 'it/index.html', 'fr': 'fr/index.html', 'de': 'de/index.html'},
    'threshold': {'en': 'eu-ets-1000-tonne-threshold.html', 'it': 'it/soglia-1000-tonnellate-eu-ets.html', 'fr': 'fr/seuil-1000-tonnes-seqe-ue.html', 'de': 'de/eu-ets-1000-tonnen-schwelle.html'},
    'yachts': {'en': 'eu-ets-superyachts.html', 'it': 'it/eu-ets-yacht.html', 'fr': 'fr/seqe-ue-yachts.html', 'de': 'de/eu-ets-yachten.html'},
}
ALTS = list(SLUG.values())

def rel(f):  # link from inside a language folder
    return '../' + f

S_PROP = 'https://climate.ec.europa.eu/areas-action/transport-decarbonisation/reducing-emissions-aviation_en'
S_ENVI = 'https://shipandbunker.com/news/emea/740476-european-parliaments-environment-committee-endorses-eu-ets-revisions'
S_COUNCIL = 'https://valtioneuvosto.fi/en/-/1410903/environment-ministers-discussed-emissions-trading-and-climate-target-in-brussels'
S_ANNEX = 'https://www.legislation.gov.uk/eudr/2009/29/annex/I/data.pdf'
S_PRICE = 'https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/121925-eu-carbon-prices-hit-new-highs-after-contract-rollover-ukas-rally-on-political-commitments'
S_EMSA = 'https://www.emsa.europa.eu/reducing-emissions/extension-ets/faq-extension-ets.html'

T = {
'it': dict(
  lang_h='Lingua', locale='it_IT', updated='Aggiornato il 21 dicembre 2026', home='Home', kicker='EU ETS per l&#39;aviazione d&#39;affari e gli yacht',
  cta='Verifica gratuita', cta_sea='Verifica per yacht e navi', calc_note='I calcolatori sono in inglese e funzionano interamente nel tuo browser: il registro dei voli non viene mai caricato.',
  nav_threshold='Soglia 1.000 t', nav_yachts='Yacht', english='English',
  foot_blurb='Consulenti indipendenti sull&#39;EU ETS per operatori aerei e armatori. Con sede a Malta, operiamo in tutta Europa.',
  foot_guides='Guide', foot_site='Sito in inglese', foot_calc_air='Calcolatore aviazione', foot_calc_sea='Calcolatore marittimo', foot_services='Servizi e prezzi', foot_contact='Contatti', foot_privacy='Privacy', foot_legal='Stime indicative, non consulenza legale',
  aside_h='Sei sopra le 1.000 t?', aside_p='Carica un anno di voli e scopri se sei coperto oggi e con la proposta. Funziona nel tuo browser.', aside_btn='Avvia la verifica',
  aside_sea_h='Il tuo yacht rientra?', aside_sea_p='Inserisci il consumo annuo di carburante, o carica un registro di navigazione.', aside_sea_btn='Avvia la verifica marittima',
  sources='Fonti', disclaimer='Informazione generale, non consulenza legale.', faq_h='Domande frequenti',
  band_h='I piani di monitoraggio vanno approvati prima del primo giorno.', band_p='Inizia con una verifica gratuita della soglia. Ricevi un risultato confermato e una nota di una pagina per il tuo accountable manager o armatore.', band_btn='Prenota la verifica gratuita',
),
'fr': dict(
  lang_h='Langue', locale='fr_FR', updated='Mis à jour le 21 décembre 2026', home='Accueil', kicker='SEQE-UE pour l&#39;aviation d&#39;affaires et les yachts',
  cta='Vérification gratuite', cta_sea='Vérification yachts et navires', calc_note='Les calculateurs sont en anglais et fonctionnent entièrement dans votre navigateur&nbsp;: votre journal de vols n&#39;est jamais envoyé.',
  nav_threshold='Seuil de 1&nbsp;000&nbsp;t', nav_yachts='Yachts', english='English',
  foot_blurb='Conseil indépendant sur le SEQE-UE pour les exploitants d&#39;aéronefs et les armateurs. Basés à Malte, nous intervenons dans toute l&#39;Europe.',
  foot_guides='Guides', foot_site='Site en anglais', foot_calc_air='Calculateur aviation', foot_calc_sea='Calculateur maritime', foot_services='Services et tarifs', foot_contact='Contact', foot_privacy='Confidentialité', foot_legal='Estimations indicatives, pas un avis juridique',
  aside_h='Dépassez-vous 1&nbsp;000&nbsp;t&nbsp;?', aside_p='Chargez une année de vols et voyez si vous êtes couvert aujourd&#39;hui et selon la proposition. Dans votre navigateur.', aside_btn='Lancer la vérification',
  aside_sea_h='Votre yacht est-il concerné&nbsp;?', aside_sea_p='Saisissez la consommation annuelle de carburant, ou chargez un journal de navigation.', aside_sea_btn='Lancer la vérification maritime',
  sources='Sources', disclaimer='Information générale, pas un avis juridique.', faq_h='Questions fréquentes',
  band_h='Les plans de surveillance doivent être approuvés avant le premier jour.', band_p='Commencez par une vérification gratuite du seuil. Vous recevez un résultat confirmé et une note d&#39;une page pour votre dirigeant responsable ou votre armateur.', band_btn='Réserver la vérification gratuite',
),
'de': dict(
  lang_h='Sprache', locale='de_DE', updated='Aktualisiert am 21. Dezember 2026', home='Start', kicker='EU-ETS für Business Aviation und Yachten',
  cta='Kostenloser Check', cta_sea='Check für Yachten und Schiffe', calc_note='Die Rechner sind auf Englisch und laufen vollständig in Ihrem Browser: Ihr Flugbuch wird nie hochgeladen.',
  nav_threshold='1.000-t-Schwelle', nav_yachts='Yachten', english='English',
  foot_blurb='Unabhängige EU-ETS-Beratung für Luftfahrzeugbetreiber und Schiffseigner. Mit Sitz auf Malta, tätig in ganz Europa.',
  foot_guides='Leitfäden', foot_site='Englische Website', foot_calc_air='Luftfahrt-Rechner', foot_calc_sea='Schifffahrts-Rechner', foot_services='Leistungen und Preise', foot_contact='Kontakt', foot_privacy='Datenschutz', foot_legal='Schätzungen, keine Rechtsberatung',
  aside_h='Liegen Sie über 1.000 t?', aside_p='Laden Sie ein Jahr Flüge und sehen Sie, ob Sie heute und nach dem Vorschlag erfasst sind. Läuft im Browser.', aside_btn='Check starten',
  aside_sea_h='Ist Ihre Yacht betroffen?', aside_sea_p='Geben Sie den jährlichen Kraftstoffverbrauch ein oder laden Sie ein Reiselog.', aside_sea_btn='Schifffahrts-Check starten',
  sources='Quellen', disclaimer='Allgemeine Information, keine Rechtsberatung.', faq_h='Häufige Fragen',
  band_h='Überwachungspläne müssen vor dem ersten Tag genehmigt sein.', band_p='Beginnen Sie mit einem kostenlosen Schwellen-Check. Sie erhalten ein bestätigtes Ergebnis und eine einseitige Notiz für Ihren Accountable Manager oder Eigner.', band_btn='Kostenlosen Check buchen',
),
}

# ------------------------------------------------------------------ content
HOME = {
'it': dict(
  title='EU ETS per operatori di aviazione d&#39;affari e yacht: la soglia di 1.000 t dal 2029 | Carbon Heading',
  desc='La Commissione propone una soglia unica di 1.000 t di CO2 per tutti gli operatori aerei dal 2029, e il Parlamento vuole includere gli yacht oltre i 24 m. Verifica gratuita.',
  h1='L&#39;EU ETS arriva per gli operatori più piccoli. Preparati prima del 2029.',
  lede='La Commissione europea propone una soglia unica di 1.000 t di CO2 all&#39;anno per tutti gli operatori aerei, e il Parlamento vuole includere gli yacht a motore oltre i 24 m. Scopri dove ti trovi in pochi minuti.',
  what_h='Cosa cambia',
  air_h='Aviazione', air_p='Oggi gli operatori commerciali sono esentati sotto i 243 voli per quadrimestre o sotto le 10.000 t l&#39;anno. La proposta del 17 luglio 2026 sostituisce queste regole con una sola soglia: 1.000 t di CO2 l&#39;anno, commerciali o privati, dal 2029. Le stime di settore parlano di circa 400 nuovi operatori.',
  sea_h='Yacht e navi', sea_p='Oggi l&#39;EU ETS copre le navi da 5.000 GT in su. La Commissione propone di includere alcuni tipi di nave da 400 GT dal 2031. La commissione ambiente del Parlamento ha votato il 7 dicembre 2026 per includere gli yacht privati a motore oltre i 24 m dal 2029.',
  route=[('17 luglio 2026', 'Proposta della Commissione', 'Soglia unica di 1.000 t per gli operatori aerei. Navi selezionate da 400 GT dal 2031.'),
         ('Dicembre 2026', 'Prime posizioni', 'La commissione ambiente del Parlamento aggiunge gli yacht oltre i 24 m. L&#39;11 dicembre i ministri non trovano un accordo: i negoziati continuano.'),
         ('2027', 'Posizioni e accordo', 'Voto in plenaria, posizione del Consiglio, poi il testo finale.'),
         ('1 gennaio 2029, previsto', 'Primo anno di monitoraggio', 'I nuovi operatori monitorano, rendicontano e restituiscono le quote.')],
  route_h='Il calendario',
  why_h='Perché iniziare adesso',
  why=[('Il piano va approvato prima', 'Il piano di monitoraggio deve essere approvato dall&#39;autorità competente prima del 1 gennaio 2029, e centinaia di operatori faranno domanda nello stesso momento.'),
       ('I dati devono essere giusti dal primo volo', 'Il carburante effettivo, le esenzioni e gli aeroporti reali vanno registrati alla fonte, nel tuo software operativo, dal primo giorno.'),
       ('Il conto è reale', 'Con quote intorno agli 85 € a tonnellata, 1.000 t costano circa 85.000 € l&#39;anno. Meglio metterlo a budget ora.'),
       ('Il conto del registro richiede tempo', 'L&#39;apertura di un conto nel registro dell&#39;Unione può richiedere due mesi o più.')],
  svc_h='Come possiamo aiutarti', svc=[('Verifica della soglia', 'Gratuita'), ('Pacchetto di preparazione: piano di monitoraggio, conto nel registro, procedure, formazione', 'da 2.500 €'), ('Supporto continuo', 'da 150 € al mese'), ('Controllo della relazione annuale', 'da 1.200 € l&#39;anno')],
  svc_note='Siamo consulenti: la tua azienda firma e presenta tutto e conserva le proprie credenziali del registro.',
  faq=[('L&#39;EU ETS si applica ai jet privati?', 'Sì, se l&#39;aereo ha una massa massima al decollo di almeno 5.700 kg e l&#39;operatore supera la soglia. Oggi gli operatori non commerciali sono coperti oltre le 1.000 t l&#39;anno; con la proposta la stessa soglia vale per tutti dal 2029.'),
       ('Quante ore di volo sono 1.000 t di CO2?', 'Circa 650-700 ore l&#39;anno con un jet leggero, circa 450 con un midsize e 250-300 con un large cabin. 1.000 t di CO2 corrispondono a circa 316 t di carburante.'),
       ('È già legge?', 'No. A dicembre 2026 è una proposta. Voto in plenaria, posizione del Consiglio e negoziati finali sono attesi nel 2027.'),
       ('Gli yacht dovranno pagare?', 'Oggi no, salvo le rare unità da 5.000 GT in su in servizio commerciale. Il Parlamento vuole includere gli yacht a motore oltre i 24 m dal 2029; il Consiglio non ha ancora una posizione.'),
       ('Quali sono le scadenze ogni anno?', 'La relazione sulle emissioni dell&#39;anno precedente entro il 31 marzo, la restituzione delle quote entro il 30 settembre.'),
       ('I miei dati sono al sicuro nei calcolatori?', 'Sì. I calcolatori funzionano interamente nel browser: il registro dei voli o di navigazione non viene mai caricato né salvato.')],
),
'fr': dict(
  title='SEQE-UE pour l&#39;aviation d&#39;affaires et les yachts&nbsp;: le seuil de 1&nbsp;000&nbsp;t dès 2029 | Carbon Heading',
  desc='La Commission propose un seuil unique de 1&nbsp;000&nbsp;t de CO2 pour tous les exploitants d&#39;aéronefs dès 2029, et le Parlement veut inclure les yachts de plus de 24&nbsp;m. Vérification gratuite.',
  h1='Le SEQE-UE arrive pour les petits exploitants. Préparez-vous avant 2029.',
  lede='La Commission européenne propose un seuil unique de 1&nbsp;000&nbsp;t de CO2 par an pour tous les exploitants d&#39;aéronefs, et le Parlement veut inclure les yachts à moteur de plus de 24&nbsp;m. Faites le point en quelques minutes.',
  what_h='Ce qui change',
  air_h='Aviation', air_p='Aujourd&#39;hui, les exploitants commerciaux sont exemptés sous 243 vols par période de quatre mois ou sous 10&nbsp;000&nbsp;t par an. La proposition du 17 juillet 2026 remplace ces règles par un seul seuil&nbsp;: 1&nbsp;000&nbsp;t de CO2 par an, commercial ou privé, dès 2029. Le secteur estime à environ 400 le nombre de nouveaux exploitants concernés.',
  sea_h='Yachts et navires', sea_p='Aujourd&#39;hui, le SEQE-UE couvre les navires de 5&nbsp;000&nbsp;GT et plus. La Commission propose d&#39;inclure certains types de navires dès 400&nbsp;GT à partir de 2031. La commission de l&#39;environnement du Parlement a voté le 7 décembre 2026 pour inclure les yachts privés à moteur de plus de 24&nbsp;m dès 2029.',
  route=[('17 juillet 2026', 'Proposition de la Commission', 'Seuil unique de 1&nbsp;000&nbsp;t pour les exploitants d&#39;aéronefs. Certains navires dès 400&nbsp;GT à partir de 2031.'),
         ('Décembre 2026', 'Premières positions', 'La commission de l&#39;environnement du Parlement ajoute les yachts de plus de 24&nbsp;m. Le 11 décembre, les ministres ne parviennent pas à un accord&nbsp;: les discussions continuent.'),
         ('2027', 'Positions et accord', 'Vote en plénière, position du Conseil, puis texte final.'),
         ('1er janvier 2029, prévu', 'Première année de surveillance', 'Les nouveaux exploitants surveillent, déclarent et restituent des quotas.')],
  route_h='Le calendrier',
  why_h='Pourquoi commencer maintenant',
  why=[('Le plan doit être approuvé avant', 'Le plan de surveillance doit être approuvé par l&#39;autorité compétente avant le 1er janvier 2029, et des centaines d&#39;exploitants déposeront leur demande en même temps.'),
       ('Les données doivent être justes dès le premier vol', 'Le carburant réel, les exemptions et les aéroports réels doivent être saisis à la source, dans votre logiciel d&#39;exploitation, dès le premier jour.'),
       ('La facture est réelle', 'Avec des quotas autour de 85&nbsp;€ la tonne, 1&nbsp;000&nbsp;t coûtent environ 85&nbsp;000&nbsp;€ par an. Mieux vaut le budgéter maintenant.'),
       ('Le compte au registre prend du temps', 'L&#39;ouverture d&#39;un compte au registre de l&#39;Union peut prendre deux mois ou plus.')],
  svc_h='Comment nous pouvons vous aider', svc=[('Vérification du seuil', 'Gratuite'), ('Pack de préparation&nbsp;: plan de surveillance, compte au registre, procédures, formation', 'à partir de 2&nbsp;500&nbsp;€'), ('Accompagnement continu', 'à partir de 150&nbsp;€ par mois'), ('Contrôle de la déclaration annuelle', 'à partir de 1&nbsp;200&nbsp;€ par an')],
  svc_note='Nous sommes conseillers&nbsp;: votre entreprise signe et dépose tout, et garde ses propres identifiants du registre.',
  faq=[('Le SEQE-UE s&#39;applique-t-il aux jets privés&nbsp;?', 'Oui, si l&#39;appareil a une masse maximale au décollage d&#39;au moins 5&nbsp;700&nbsp;kg et que l&#39;exploitant dépasse le seuil. Aujourd&#39;hui, les exploitants non commerciaux sont couverts au-delà de 1&nbsp;000&nbsp;t par an&nbsp;; avec la proposition, ce seuil s&#39;applique à tous dès 2029.'),
       ('Combien d&#39;heures de vol représentent 1&nbsp;000&nbsp;t de CO2&nbsp;?', 'Environ 650 à 700&nbsp;heures par an en jet léger, environ 450 en midsize et 250 à 300 en large cabin. 1&nbsp;000&nbsp;t de CO2 correspondent à environ 316&nbsp;t de carburant.'),
       ('Est-ce déjà la loi&nbsp;?', 'Non. En décembre 2026, c&#39;est une proposition. Le vote en plénière, la position du Conseil et les négociations finales sont attendus en 2027.'),
       ('Les yachts devront-ils payer&nbsp;?', 'Pas aujourd&#39;hui, sauf les rares unités de 5&nbsp;000&nbsp;GT et plus en service commercial. Le Parlement veut inclure les yachts à moteur de plus de 24&nbsp;m dès 2029&nbsp;; le Conseil n&#39;a pas encore de position.'),
       ('Quelles sont les échéances chaque année&nbsp;?', 'La déclaration des émissions de l&#39;année précédente avant le 31 mars, la restitution des quotas avant le 30 septembre.'),
       ('Mes données sont-elles en sécurité dans les calculateurs&nbsp;?', 'Oui. Les calculateurs fonctionnent entièrement dans votre navigateur&nbsp;: votre journal de vols ou de navigation n&#39;est jamais envoyé ni stocké.')],
),
'de': dict(
  title='EU-ETS für Business Aviation und Yachten: die 1.000-t-Schwelle ab 2029 | Carbon Heading',
  desc='Die Kommission schlägt ab 2029 eine einheitliche Schwelle von 1.000 t CO2 für alle Luftfahrzeugbetreiber vor, das Parlament will Yachten über 24 m einbeziehen. Kostenloser Check.',
  h1='Der EU-Emissionshandel kommt für kleine Betreiber. Seien Sie vor 2029 bereit.',
  lede='Die Europäische Kommission schlägt eine einheitliche Schwelle von 1.000 t CO2 pro Jahr für alle Luftfahrzeugbetreiber vor, und das Parlament will Motoryachten über 24 m einbeziehen. Finden Sie in wenigen Minuten heraus, wo Sie stehen.',
  what_h='Was sich ändert',
  air_h='Luftfahrt', air_p='Heute sind gewerbliche Betreiber unter 243 Flügen je Viermonatszeitraum oder unter 10.000 t pro Jahr befreit. Der Vorschlag vom 17. Juli 2026 ersetzt diese Regeln durch eine einzige Schwelle: 1.000 t CO2 pro Jahr, gewerblich oder privat, ab 2029. Branchenschätzungen gehen von rund 400 neu erfassten Betreibern aus.',
  sea_h='Yachten und Schiffe', sea_p='Heute erfasst das EU-ETS Schiffe ab 5.000 GT. Die Kommission schlägt vor, ausgewählte Schiffstypen ab 400 GT ab 2031 einzubeziehen. Der Umweltausschuss des Parlaments hat am 7. Dezember 2026 dafür gestimmt, private Motoryachten über 24 m ab 2029 einzubeziehen.',
  route=[('17. Juli 2026', 'Vorschlag der Kommission', 'Einheitliche 1.000-t-Schwelle für Luftfahrzeugbetreiber. Ausgewählte Schiffe ab 400 GT ab 2031.'),
         ('Dezember 2026', 'Erste Positionen', 'Der Umweltausschuss des Parlaments nimmt Yachten über 24 m auf. Am 11. Dezember einigen sich die Minister nicht: Die Verhandlungen gehen weiter.'),
         ('2027', 'Positionen und Einigung', 'Abstimmung im Plenum, Position des Rates, dann der endgültige Text.'),
         ('1. Januar 2029, erwartet', 'Erstes Überwachungsjahr', 'Neu erfasste Betreiber überwachen, berichten und geben Zertifikate ab.')],
  route_h='Der Zeitplan',
  why_h='Warum Sie jetzt beginnen sollten',
  why=[('Der Plan muss vorher genehmigt sein', 'Der Überwachungsplan muss vor dem 1. Januar 2029 von der zuständigen Behörde genehmigt werden, und Hunderte von Betreibern beantragen ihn gleichzeitig.'),
       ('Die Daten müssen ab dem ersten Flug stimmen', 'Tatsächlicher Kraftstoff, Ausnahmen und tatsächliche Flughäfen müssen an der Quelle, in Ihrer Betriebssoftware, ab dem ersten Tag erfasst werden.'),
       ('Die Rechnung ist real', 'Bei Zertifikatspreisen um 85 € pro Tonne kosten 1.000 t rund 85.000 € pro Jahr. Planen Sie es jetzt ein.'),
       ('Das Registerkonto braucht Zeit', 'Die Eröffnung eines Kontos im Unionsregister kann zwei Monate oder länger dauern.')],
  svc_h='Wie wir helfen', svc=[('Schwellen-Check', 'Kostenlos'), ('Vorbereitungspaket: Überwachungsplan, Registerkonto, Verfahren, Schulung', 'ab 2.500 €'), ('Laufende Unterstützung', 'ab 150 € im Monat'), ('Prüfung des Jahresberichts', 'ab 1.200 € im Jahr')],
  svc_note='Wir beraten: Ihr Unternehmen unterzeichnet und reicht alles selbst ein und behält seine eigenen Registerzugänge.',
  faq=[('Gilt das EU-ETS für Privatjets?', 'Ja, wenn das Luftfahrzeug eine höchstzulässige Startmasse von mindestens 5.700 kg hat und der Betreiber die Schwelle überschreitet. Heute sind nichtgewerbliche Betreiber ab 1.000 t pro Jahr erfasst; nach dem Vorschlag gilt diese Schwelle ab 2029 für alle.'),
       ('Wie viele Flugstunden sind 1.000 t CO2?', 'Rund 650 bis 700 Stunden pro Jahr mit einem Light Jet, etwa 450 mit einem Midsize-Jet und 250 bis 300 mit einem Large-Cabin-Jet. 1.000 t CO2 entsprechen etwa 316 t Kraftstoff.'),
       ('Ist das schon Gesetz?', 'Nein. Im Dezember 2026 ist es ein Vorschlag. Plenarabstimmung, Ratsposition und abschließende Verhandlungen werden 2027 erwartet.'),
       ('Müssen Yachten zahlen?', 'Heute nicht, abgesehen von den seltenen gewerblichen Einheiten ab 5.000 GT. Das Parlament will Motoryachten über 24 m ab 2029 einbeziehen; der Rat hat noch keine Position.'),
       ('Welche Fristen gelten jedes Jahr?', 'Der Emissionsbericht für das Vorjahr bis 31. März, die Abgabe der Zertifikate bis 30. September.'),
       ('Sind meine Daten in den Rechnern sicher?', 'Ja. Die Rechner laufen vollständig in Ihrem Browser: Ihr Flug- oder Reiselog wird nie hochgeladen oder gespeichert.')],
),
}

THRESH = {
'it': dict(
  title='La soglia EU ETS di 1.000 tonnellate per l&#39;aviazione d&#39;affari | Carbon Heading',
  desc='Cosa significa la proposta di soglia unica di 1.000 t di CO2 dal 2029: chi coinvolge, quante ore di volo sono e il calendario.',
  h1='La soglia EU ETS di 1.000 tonnellate', lede='Cosa significa la proposta del 2026 per l&#39;aviazione d&#39;affari: chi coinvolge, quante ore di volo sono e cosa fare adesso.',
  body='''<h2>Le regole di oggi</h2><p>L&#39;EU ETS copre i voli tra aeroporti dello Spazio economico europeo e le partenze verso la Svizzera e il Regno Unito. Ne restano fuori:</p>
<ul><li>gli aerei con massa massima al decollo inferiore a 5.700 kg;</li><li>gli operatori commerciali con meno di 243 voli in ciascun quadrimestre, o meno di 10.000 t l&#39;anno;</li><li>gli operatori non commerciali sotto le 1.000 t l&#39;anno, regola valida fino al 2030.</li></ul>
<h2>Cosa propone la Commissione</h2><p>Il 17 luglio 2026 la Commissione ha proposto di sostituire questi criteri con una sola soglia: 1.000 t di CO2 l&#39;anno per ogni operatore aereo, commerciale o no, con il primo anno di monitoraggio previsto nel 2029. Il numero di voli non conta più: contano solo le emissioni. Molti operatori charter oggi esentati entrerebbero nel sistema.</p>
<h2>Quante ore di volo sono 1.000 t</h2><p>Ogni tonnellata di carburante produce 3,16 t di CO2, quindi 1.000 t di CO2 corrispondono a circa 316 t di carburante.</p>
<div class="scroll"><table><thead><tr><th>Aereo tipico</th><th class="n">Consumo orario</th><th class="n">Ore per 1.000 t</th></tr></thead><tbody>
<tr><td>Jet leggero</td><td class="n">circa 470 kg</td><td class="n">circa 670</td></tr><tr><td>Jet midsize</td><td class="n">circa 700 kg</td><td class="n">circa 450</td></tr><tr><td>Super-midsize</td><td class="n">circa 900 kg</td><td class="n">circa 350</td></tr><tr><td>Large cabin</td><td class="n">circa 1.200 kg</td><td class="n">circa 260</td></tr></tbody></table></div>
<p>Sono medie per ora di blocco. Contano solo i voli coperti dal sistema.</p>
<h2>A che punto siamo</h2><p>La commissione ambiente del Parlamento ha sostenuto la proposta il 7 dicembre 2026. L&#39;11 dicembre i ministri dell&#39;ambiente non hanno trovato un accordo sulla posizione del Consiglio, quindi i negoziati proseguono nel 2027. Finché il testo non è adottato, date e soglie possono cambiare.</p>
<h2>Cosa fare adesso</h2><p>Calcola il tuo numero: basta un anno di voli. Se sei vicino o sopra le 1.000 t, prevedi il piano di monitoraggio, il conto nel registro dell&#39;Unione e un budget per le quote: a circa 85 € la tonnellata, 1.000 t costano circa 85.000 € l&#39;anno.</p>''',
),
'fr': dict(
  title='Le seuil SEQE-UE de 1&nbsp;000 tonnes pour l&#39;aviation d&#39;affaires | Carbon Heading',
  desc='Ce que signifie la proposition de seuil unique de 1&nbsp;000&nbsp;t de CO2 dès 2029&nbsp;: qui est concerné, combien d&#39;heures de vol cela représente et le calendrier.',
  h1='Le seuil SEQE-UE de 1&nbsp;000 tonnes', lede='Ce que la proposition de 2026 signifie pour l&#39;aviation d&#39;affaires&nbsp;: qui est concerné, combien d&#39;heures de vol cela représente et quoi faire maintenant.',
  body='''<h2>Les règles actuelles</h2><p>Le SEQE-UE couvre les vols entre aéroports de l&#39;Espace économique européen et les départs vers la Suisse et le Royaume-Uni. En sont exclus&nbsp;:</p>
<ul><li>les aéronefs dont la masse maximale au décollage est inférieure à 5&nbsp;700&nbsp;kg&nbsp;;</li><li>les exploitants commerciaux effectuant moins de 243 vols par période de quatre mois, ou émettant moins de 10&nbsp;000&nbsp;t par an&nbsp;;</li><li>les exploitants non commerciaux sous 1&nbsp;000&nbsp;t par an, une règle en vigueur jusqu&#39;en 2030.</li></ul>
<h2>Ce que propose la Commission</h2><p>Le 17 juillet 2026, la Commission a proposé de remplacer ces critères par un seuil unique&nbsp;: 1&nbsp;000&nbsp;t de CO2 par an pour tout exploitant d&#39;aéronefs, commercial ou non, avec une première année de surveillance prévue en 2029. Le nombre de vols ne compte plus&nbsp;: seules les émissions comptent. De nombreux exploitants charter aujourd&#39;hui exemptés entreraient dans le système.</p>
<h2>Combien d&#39;heures de vol pour 1&nbsp;000&nbsp;t</h2><p>Chaque tonne de carburant produit 3,16&nbsp;t de CO2&nbsp;: 1&nbsp;000&nbsp;t de CO2 correspondent donc à environ 316&nbsp;t de carburant.</p>
<div class="scroll"><table><thead><tr><th>Appareil type</th><th class="n">Consommation horaire</th><th class="n">Heures pour 1&nbsp;000&nbsp;t</th></tr></thead><tbody>
<tr><td>Jet léger</td><td class="n">environ 470&nbsp;kg</td><td class="n">environ 670</td></tr><tr><td>Jet midsize</td><td class="n">environ 700&nbsp;kg</td><td class="n">environ 450</td></tr><tr><td>Super-midsize</td><td class="n">environ 900&nbsp;kg</td><td class="n">environ 350</td></tr><tr><td>Large cabin</td><td class="n">environ 1&nbsp;200&nbsp;kg</td><td class="n">environ 260</td></tr></tbody></table></div>
<p>Ce sont des moyennes par heure bloc. Seuls les vols couverts par le système comptent.</p>
<h2>Où en est-on</h2><p>La commission de l&#39;environnement du Parlement a soutenu la proposition le 7 décembre 2026. Le 11 décembre, les ministres de l&#39;environnement ne sont pas parvenus à un accord sur la position du Conseil&nbsp;: les négociations se poursuivent en 2027. Tant que le texte n&#39;est pas adopté, les dates et les seuils peuvent changer.</p>
<h2>Que faire maintenant</h2><p>Calculez votre chiffre&nbsp;: une année de vols suffit. Si vous êtes proche ou au-dessus de 1&nbsp;000&nbsp;t, prévoyez le plan de surveillance, le compte au registre de l&#39;Union et un budget pour les quotas&nbsp;: à environ 85&nbsp;€ la tonne, 1&nbsp;000&nbsp;t coûtent environ 85&nbsp;000&nbsp;€ par an.</p>''',
),
'de': dict(
  title='Die EU-ETS-Schwelle von 1.000 Tonnen für die Business Aviation | Carbon Heading',
  desc='Was die vorgeschlagene einheitliche Schwelle von 1.000 t CO2 ab 2029 bedeutet: wen sie erfasst, wie viele Flugstunden das sind und der Zeitplan.',
  h1='Die EU-ETS-Schwelle von 1.000 Tonnen', lede='Was der Vorschlag von 2026 für die Business Aviation bedeutet: wen er erfasst, wie viele Flugstunden das sind und was jetzt zu tun ist.',
  body='''<h2>Die heutigen Regeln</h2><p>Das EU-ETS erfasst Flüge zwischen Flughäfen im Europäischen Wirtschaftsraum sowie Abflüge in die Schweiz und das Vereinigte Königreich. Ausgenommen sind:</p>
<ul><li>Luftfahrzeuge mit einer höchstzulässigen Startmasse unter 5.700 kg;</li><li>gewerbliche Betreiber mit weniger als 243 Flügen in jedem Viermonatszeitraum oder weniger als 10.000 t pro Jahr;</li><li>nichtgewerbliche Betreiber unter 1.000 t pro Jahr, eine Regel, die bis 2030 gilt.</li></ul>
<h2>Was die Kommission vorschlägt</h2><p>Am 17. Juli 2026 hat die Kommission vorgeschlagen, diese Kriterien durch eine einzige Schwelle zu ersetzen: 1.000 t CO2 pro Jahr für jeden Luftfahrzeugbetreiber, gewerblich oder nicht, mit dem ersten Überwachungsjahr voraussichtlich 2029. Die Zahl der Flüge zählt nicht mehr, nur noch die Emissionen. Viele heute befreite Charterbetreiber würden erfasst.</p>
<h2>Wie viele Flugstunden sind 1.000 t</h2><p>Jede Tonne Kraftstoff erzeugt 3,16 t CO2. 1.000 t CO2 entsprechen also rund 316 t Kraftstoff.</p>
<div class="scroll"><table><thead><tr><th>Typisches Luftfahrzeug</th><th class="n">Verbrauch pro Stunde</th><th class="n">Stunden bis 1.000 t</th></tr></thead><tbody>
<tr><td>Light Jet</td><td class="n">etwa 470 kg</td><td class="n">etwa 670</td></tr><tr><td>Midsize-Jet</td><td class="n">etwa 700 kg</td><td class="n">etwa 450</td></tr><tr><td>Super-Midsize</td><td class="n">etwa 900 kg</td><td class="n">etwa 350</td></tr><tr><td>Large Cabin</td><td class="n">etwa 1.200 kg</td><td class="n">etwa 260</td></tr></tbody></table></div>
<p>Das sind Durchschnittswerte pro Blockstunde. Es zählen nur Flüge, die das System erfasst.</p>
<h2>Wo wir stehen</h2><p>Der Umweltausschuss des Parlaments hat den Vorschlag am 7. Dezember 2026 unterstützt. Am 11. Dezember haben sich die Umweltminister nicht auf eine Ratsposition geeinigt; die Verhandlungen gehen 2027 weiter. Bis der Text angenommen ist, können sich Termine und Schwellen ändern.</p>
<h2>Was jetzt zu tun ist</h2><p>Berechnen Sie Ihre Zahl: Ein Jahr Flüge genügt. Liegen Sie nahe an oder über 1.000 t, planen Sie den Überwachungsplan, das Konto im Unionsregister und ein Budget für Zertifikate ein: Bei rund 85 € pro Tonne kosten 1.000 t etwa 85.000 € pro Jahr.</p>''',
),
}

YACHT = {
'it': dict(
  title='EU ETS per gli yacht: cosa cambia dal 2029 | Carbon Heading',
  desc='Gli yacht oltre i 24 m potrebbero entrare nell&#39;EU ETS dal 2029. Come si calcolano le emissioni, chi paga e quanto può costare.',
  h1='EU ETS per gli yacht', lede='Il Parlamento vuole includere gli yacht a motore oltre i 24 m dal 2029. Ecco come funzionerebbe e cosa preparare.',
  body='''<h2>Dove siamo</h2><p>Oggi l&#39;EU ETS copre le navi da 5.000 GT in su che trasportano passeggeri o merci a fini commerciali, quindi quasi nessuno yacht. Il 7 dicembre 2026 la commissione ambiente del Parlamento ha votato per includere gli yacht privati a motore oltre i 24 m dal 2029. La proposta della Commissione, invece, riguarda alcuni tipi di nave da 400 GT dal 2031 e non cita gli yacht. Il Consiglio non ha ancora una posizione: il testo finale è atteso nel 2027.</p>
<h2>Come si contano le emissioni</h2><ul><li>Il carburante consumato si moltiplica per un fattore di emissione: circa 3,2 t di CO2 per tonnellata di gasolio marino.</li><li>I viaggi tra porti UE o SEE e le soste in banchina in quei porti contano al 100 %.</li><li>I viaggi da o verso porti fuori dall&#39;UE contano al 50 %.</li></ul>
<h2>Chi paga</h2><p>Il responsabile è la &laquo;società di navigazione&raquo;: l&#39;armatore registrato, oppure la società ISM se l&#39;armatore le conferisce mandato per iscritto. La legge consente di recuperare il costo da chi controlla carburante o itinerari per contratto, quindi i contratti di charter avranno bisogno di una clausola sulle emissioni.</p>
<h2>Quanto può costare</h2><p>Un grande yacht a motore che consuma 400 t di carburante l&#39;anno emette circa 1.250 t di CO2. A seconda di quanto ricade nell&#39;UE, il costo può arrivare a decine di migliaia di euro l&#39;anno, con quote intorno agli 85 € la tonnellata.</p>
<h2>Cosa preparare</h2><p>Il passo più utile adesso è avere un anno di dati su carburante e viaggi in un unico posto. Servirà per il piano di monitoraggio, per la rendicontazione in THETIS-MRV e per il conto nel registro dell&#39;Unione.</p>''',
),
'fr': dict(
  title='SEQE-UE pour les yachts&nbsp;: ce qui change dès 2029 | Carbon Heading',
  desc='Les yachts de plus de 24&nbsp;m pourraient entrer dans le SEQE-UE dès 2029. Comment les émissions sont calculées, qui paie et combien cela peut coûter.',
  h1='Le SEQE-UE pour les yachts', lede='Le Parlement veut inclure les yachts à moteur de plus de 24&nbsp;m dès 2029. Voici comment cela fonctionnerait et quoi préparer.',
  body='''<h2>Où en est-on</h2><p>Aujourd&#39;hui, le SEQE-UE couvre les navires de 5&nbsp;000&nbsp;GT et plus qui transportent des passagers ou des marchandises à des fins commerciales, donc presque aucun yacht. Le 7 décembre 2026, la commission de l&#39;environnement du Parlement a voté pour inclure les yachts privés à moteur de plus de 24&nbsp;m dès 2029. La proposition de la Commission vise, elle, certains types de navires dès 400&nbsp;GT à partir de 2031 et ne mentionne pas les yachts. Le Conseil n&#39;a pas encore de position&nbsp;: le texte final est attendu en 2027.</p>
<h2>Comment les émissions sont comptées</h2><ul><li>Le carburant consommé est multiplié par un facteur d&#39;émission&nbsp;: environ 3,2&nbsp;t de CO2 par tonne de gazole marin.</li><li>Les voyages entre ports de l&#39;UE ou de l&#39;EEE et les escales à quai dans ces ports comptent à 100&nbsp;%.</li><li>Les voyages depuis ou vers un port hors UE comptent à 50&nbsp;%.</li></ul>
<h2>Qui paie</h2><p>Le responsable est la &laquo; compagnie maritime &raquo;&nbsp;: le propriétaire enregistré, ou la compagnie ISM si le propriétaire lui donne mandat par écrit. La loi permet de récupérer le coût auprès de celui qui contrôle le carburant ou les itinéraires par contrat&nbsp;; les contrats de charter auront donc besoin d&#39;une clause sur les émissions.</p>
<h2>Combien cela peut coûter</h2><p>Un grand yacht à moteur qui consomme 400&nbsp;t de carburant par an émet environ 1&nbsp;250&nbsp;t de CO2. Selon la part qui relève de l&#39;UE, la facture peut atteindre plusieurs dizaines de milliers d&#39;euros par an, avec des quotas autour de 85&nbsp;€ la tonne.</p>
<h2>Que préparer</h2><p>L&#39;étape la plus utile dès maintenant&nbsp;: réunir une année de données de carburant et de voyages en un seul endroit. Elles serviront au plan de surveillance, à la déclaration dans THETIS-MRV et au compte au registre de l&#39;Union.</p>''',
),
'de': dict(
  title='EU-ETS für Yachten: was sich ab 2029 ändert | Carbon Heading',
  desc='Yachten über 24 m könnten ab 2029 in das EU-ETS fallen. Wie Emissionen berechnet werden, wer zahlt und was es kosten kann.',
  h1='EU-ETS für Yachten', lede='Das Parlament will Motoryachten über 24 m ab 2029 einbeziehen. So würde es funktionieren, und das sollten Sie vorbereiten.',
  body='''<h2>Wo wir stehen</h2><p>Heute erfasst das EU-ETS Schiffe ab 5.000 GT, die gewerblich Passagiere oder Fracht befördern, also fast keine Yachten. Am 7. Dezember 2026 hat der Umweltausschuss des Parlaments dafür gestimmt, private Motoryachten über 24 m ab 2029 einzubeziehen. Der Vorschlag der Kommission betrifft dagegen ausgewählte Schiffstypen ab 400 GT ab 2031 und nennt Yachten nicht. Der Rat hat noch keine Position; der endgültige Text wird 2027 erwartet.</p>
<h2>Wie Emissionen gezählt werden</h2><ul><li>Der verbrauchte Kraftstoff wird mit einem Emissionsfaktor multipliziert: rund 3,2 t CO2 je Tonne Marinediesel.</li><li>Fahrten zwischen Häfen in der EU oder im EWR und Liegezeiten in diesen Häfen zählen zu 100 %.</li><li>Fahrten von oder zu Häfen außerhalb der EU zählen zu 50 %.</li></ul>
<h2>Wer zahlt</h2><p>Verantwortlich ist die &bdquo;Schifffahrtsgesellschaft&ldquo;: der eingetragene Eigner oder die ISM-Gesellschaft, wenn der Eigner sie schriftlich beauftragt. Das Gesetz erlaubt, die Kosten von demjenigen zurückzufordern, der vertraglich über Kraftstoff oder Routen entscheidet. Charterverträge brauchen daher eine Emissionsklausel.</p>
<h2>Was es kosten kann</h2><p>Eine große Motoryacht, die 400 t Kraftstoff pro Jahr verbraucht, emittiert rund 1.250 t CO2. Je nachdem, wie viel davon in der EU anfällt, kann die Rechnung bei Zertifikatspreisen um 85 € pro Tonne mehrere zehntausend Euro pro Jahr erreichen.</p>
<h2>Was Sie vorbereiten sollten</h2><p>Der wichtigste Schritt jetzt: ein Jahr Kraftstoff- und Reisedaten an einem Ort. Sie brauchen sie für den Überwachungsplan, die Berichterstattung in THETIS-MRV und das Konto im Unionsregister.</p>''',
),
}

SRC_LABELS = {'it': ['Proposta della Commissione, 17 luglio 2026', 'Voto della commissione ambiente del Parlamento', 'Consiglio Ambiente, 11 dicembre 2026', 'Direttiva ETS, allegato I', 'Prezzo delle quote, S&amp;P Global', 'EMSA, FAQ sull&#39;ETS marittimo'],
              'fr': ['Proposition de la Commission, 17 juillet 2026', 'Vote de la commission de l&#39;environnement du Parlement', 'Conseil Environnement, 11 décembre 2026', 'Directive SEQE, annexe I', 'Prix des quotas, S&amp;P Global', 'AESM, FAQ sur le SEQE maritime'],
              'de': ['Vorschlag der Kommission, 17. Juli 2026', 'Abstimmung im Umweltausschuss des Parlaments', 'Umweltrat, 11. Dezember 2026', 'ETS-Richtlinie, Anhang I', 'Zertifikatspreis, S&amp;P Global', 'EMSA, FAQ zum maritimen ETS']}
SRC_URLS = [S_PROP, S_ENVI, S_COUNCIL, S_ANNEX, S_PRICE, S_EMSA]

# ------------------------------------------------------------------ page builders
def band(t):
    return (f'<section class="band"><div class="wrap"><div class="split"><h2>{t["band_h"]}</h2><div><p>{t["band_p"]}</p>'
            f'<p><a class="btn go" href="{rel("contact.html?service=check")}">{t["band_btn"]}</a></p></div></div></div></section>')

def faq_block(t, items):
    rows = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section id="faq"><div class="wrap"><div class="split"><h2>{t["faq_h"]}</h2><p>{t["updated"]}.</p></div><div class="faq">{rows}</div></div></section>'

def sources(t, lang, idx):
    return ' · '.join(f'<a href="{SRC_URLS[i]}" rel="noopener">{SRC_LABELS[lang][i]}</a>' for i in idx)

def build():
    for L in LANGS:
        t, h, th, y = T[L], HOME[L], THRESH[L], YACHT[L]
        here = lambda k: rel(SLUG[k][L])   # written as ../it/x.html so clean_urls can map it
        route = ''.join(f'<div class="wp{" done" if i < 2 else " next" if i == 2 else ""}"><div class="when">{w}</div><h3>{a}</h3><p>{b}</p></div>' for i, (w, a, b) in enumerate(h['route']))
        why = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in h['why'])
        svc = ''.join(f'<tr><td>{a}</td><td class="n">{b}</td></tr>' for a, b in h['svc'])
        body = f'''<div class="hero"><div class="wrap"><p class="kicker">{t["kicker"]}</p><h1>{h["h1"]}</h1><p class="lede">{h["lede"]}</p>
<p class="ctas"><a class="btn go" href="{rel("aviation.html#check")}">{t["cta"]}</a> <a class="btn line" href="{rel("marine.html#check")}">{t["cta_sea"]}</a></p><p class="muted small">{t["calc_note"]}</p></div></div>
<section class="i18n"><div class="wrap"><h2>{h["what_h"]}</h2><div class="duo i18n-duo"><div><h3>{h["air_h"]}</h3><p>{h["air_p"]}</p><p><a href="{here("threshold")}">{t["nav_threshold"]}</a></p></div><div><h3>{h["sea_h"]}</h3><p>{h["sea_p"]}</p><p><a href="{here("yachts")}">{t["nav_yachts"]}</a></p></div></div></div></section>
<section class="i18n"><div class="wrap"><h2>{h["route_h"]}</h2><div class="route">{route}</div></div></section>
<section class="i18n" id="why-now"><div class="wrap"><h2>{h["why_h"]}</h2><div class="principles two">{why}</div></div></section>
<section class="i18n"><div class="wrap"><h2>{h["svc_h"]}</h2><div class="scroll"><table><tbody>{svc}</tbody></table></div><p class="muted">{h["svc_note"]} <a href="{rel("services.html")}">{t["foot_services"]}</a></p></div></section>
{faq_block(t, h["faq"])}{band(t)}'''
        add(file=SLUG['home'][L], lang=L, prio='0.8', title=h['title'], desc=h['desc'], body=body, faq=h['faq'],
            crumbs=[(t['home'], SLUG['home'][L])])
        for key, d, aside, idx in (('threshold', th, 'air', [0, 1, 2, 3, 4]), ('yachts', y, 'sea', [1, 0, 2, 5, 4])):
            if aside == 'air':
                panel = f'<div class="panel dark"><h3>{t["aside_h"]}</h3><p>{t["aside_p"]}</p><a class="btn" href="{rel("aviation.html#check")}">{t["aside_btn"]}</a></div>'
            else:
                panel = f'<div class="panel dark"><h3>{t["aside_sea_h"]}</h3><p>{t["aside_sea_p"]}</p><a class="btn" href="{rel("marine.html#check")}">{t["aside_sea_btn"]}</a></div>'
            b = f'''<div class="wrap"><div class="article"><article class="prose">
<p class="crumbs"><a href="{rel(SLUG["home"][L])}">{t["home"]}</a></p><h1>{d["h1"]}</h1><p class="lede">{d["lede"]}</p><p class="meta">Carbon Heading. {t["updated"]}.</p>
{d["body"]}<p class="muted small">{t["calc_note"]}</p>
<p class="src">{t["sources"]}: {sources(t, L, idx)}. {t["disclaimer"]}</p></article>
<aside class="aside">{panel}</aside></div></div>''' + band(t)
            add(file=SLUG[key][L], lang=L, title=d['title'], desc=d['desc'], body=b, ogtype='article', og=d['h1'],
                crumbs=[(t['home'], SLUG['home'][L]), (d['h1'], SLUG[key][L])],
                ld=[{"@type": "Article", "headline": d['h1'], "description": d['desc'], "datePublished": UPDATED, "dateModified": UPDATED,
                     "author": {"@id": BASE + "#org"}, "publisher": {"@id": BASE + "#org"}, "mainEntityOfPage": BASE + SLUG[key][L], "inLanguage": L}])

build()
