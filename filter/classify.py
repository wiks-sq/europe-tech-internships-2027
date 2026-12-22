"""Title-based filter: is this an early-career tech role, of which type and in which field?
Precision first: when a title is ambiguous it is left out."""
import re

I = re.I
def rx(s): return re.compile(s, I | re.X)

# ---- role type -------------------------------------------------------------------------------
THESIS = rx(r"\b(master|bachelor|diplom|masters|msc|bsc|student)?[\s'-]*(thesis|theses|abschlussarbeit\w*|masterarbeit\w*|bachelorarbeit\w*|diplomarbeit\w*|afstudeer\w*|examensarbete\w*|exjobb\w*|diplomityö\w*|speciale)\b")
WORKSTUD = rx(r"\b(werk\s?-?student\w*|working[\s-]student\w*|studentische\w*|student\s?(assistant|worker|job)|studentermedhj\w+|studentmedhj\w+|studentermedarbejder\w*|part[\s-]time\s+student|studentenjob|hiwi)\b")
APPR = rx(r"\b(alternan\w+|degree\s+apprentice\w*|graduate\s+apprentice\w*)\b")   # school-leaver apprenticeships are out of scope
INTERN = rx(r"""\b(interns?|internships?|stagiaires?|stagiair\w*|stagista|stagisti|praktik(a|um|ums|ant\w*|plats\w*|er|anter)?|pflichtpraktik\w*|
  praxissemester|prácticas|practicas|becari[oa]s?|tirocini\w*|staż\w*|stażyst\w*|praktyk[ia]?|praktykant\w*|harjoittelija\w*|harjoittelu\w*|
  kesätyö\w*|kesäharjoittelija\w*|estági\w*|estagi\w*|gyakornok\w*|gyakornoki|stáž\w*|stáži\w*|stagiar\w*|industrial\s+placement|
  placement\s+(year|student)|summer\s+(students?|analysts?|associates?|placement|jobs?|trainees?|engineers?)|sommerjobb?|sommar(jobb|praktik\w*)|year\s+in\s+industry|praktikų|praktika)\b""")
STAGE = rx(r"\bstage\b")
STAGE_BAD = rx(r"\b(early|late|growth|seed|first|main|back|front|multi|next|any|all|two|live|pre|end)[\s-]*stage\b|\bstage\s*(\d|[ivx]+\b|manager|technician|hand|design|light)")
VIE = re.compile(r"\bV\.?I\.?E\b\.?")          # French Volontariat International en Entreprise, case sensitive
GRAD = rx(r"""\b(graduates?|new[\s-]grads?|grad\s+(scheme|program\w*|role|engineer|developer|software|20\d\d)|university\s+grad\w*|recent\s+grad\w*|
  absolvent\w*|early[\s-]careers?|entry[\s-]level|campus\s+(hire|analyst|graduate)|trainee\w*|traineeship\w*|berufseinst\w+|jeunes?\s+diplôm\w+|
  young\s+graduate|nyexad\w*|nyutdann\w*|vastavalmistun\w*)\b""")

# ---- never early career, or not a real opening ------------------------------------------------
BAD = rx(r"""\b(senior|sr|lead|principal|staff|head|director|manager\s+of|vp|chief|expert|experienced|architect\w*|professor|phd\s+graduate|
  post[\s-]?doc\w*|postgraduate\s+doctor|unpaid|onbezoldigd|volunteer|ehrenamt\w*|talent\s?(pool|community|network)|initiativ\w*|spontan\w*|
  speculative|open\s+application|general\s+application|unsolicited|candidature\s+(libre|spontan\w+)|candidatura\s+(espont\w+|spontanea)|
  open\s+sollicitatie|register\s+(your\s+)?interest|expression\s+of\s+interest|future\s+(opportunit\w+|openings?)|
  pipeline\s+(posting|role)|evergreen|test\s?job|do\s+not\s+apply|dummy|ausbildung\w*|auszubildende\w*|azubi\w*|duales?|dualer|schüler\w*|
  lehrling\w*|lehrstelle|lehrjahr\w*|efz|apprentice(ship)?(?!\w)(?<!degree\sapprentice)|monteur\w*|technicien\w*\s+de\s+maintenance|business\s+d[ée]velop\w*|work\s+experience|bootcamp|instructor|tutor|teacher|workshop\w*|kookworkshop|career\s+(week|day|fair|event)|livestream|webinar|hackathon|mechanic|teleoperator|remote\s+operator|fachoberschul\w*|ing[ée]nieur\w*\s+d.affaires|australia|india|usa|united\s+states|canada|singapore|enseignant\w*|formateur\w*|trainer|coach|
  recruit\w*|recrut\w*|talent\s+(acquisition|development)|sourc(er|ing)|internal|campus\s+ambassador|supervisor|coordinator)\b""")

# ---- fields, first match wins ------------------------------------------------------------------
FIELDS = [
 ("quant", rx(r"\b(quant|quants|quantitative\s+(trad\w+|research\w*|analy\w+|dev\w+|strateg\w+|risk|finance)|algo(rithmic)?\s+trad\w+|trading\s+(system|technolog)\w*|systematic\s+trad\w*)\b")),
 ("data-ai", rx(r"""\b(data\s*(scien\w*|engineer\w*|anal\w+|platform|&|and\s+(ai|analytics)|management|governance|quality|visuali[sz]ation|steward|warehouse\w*|ops|mining|architecture|intelligence|driven|automation|consult\w+|développ\w+|ingén\w+|strateg\w+)?|
   (business|product|data|digital|web|people|marketing)\s+analytics|analytics|big\s?data|datenanaly\w*|dataanaly\w*|datawetenschap\w*|machine\s+learning|deep\s+learning|ml|mlops|ai|a\.i\.|ki|ia|ai/ml|genai|llms?|nlp|
   artificial\s+intelligence|künstliche\w*\s+intelligenz|intelligence\s+artificielle|inteligencia\s+artificial|kunstmatige\s+intelligentie|computer\s+vision|reinforcement\s+learning|
   business\s+intelligence|bi|power\s?bi|data[a-zäöü]{0,3}(science|scientist|engineer|analyst\w*)|research\s+scientist|applied\s+scientist|computational\s+\w+|bioinformati\w+)\b
   |\bki-|\bai-|\bdata-|\bdaten(?!schutz)""")),
 ("security-infra", rx(r"""\b(cyber\w*|security\s+(engineer\w*|analyst|operations|research\w*|consult\w+|software|architecture)|information\s+security|it[\s-]?security|it-sicherheit\w*|infosec|cybers[ée]curit\w*|sécurité\s+(informatique|si|des\s+systèmes)|pentest\w*|penetration\s+test\w*|soc\s+analyst|
   devops|devsecops|sre|site\s+reliability|cloud|platform\s+engineer\w*|infrastructure\s+(engineer\w*|it)|infrastructures?\s+(cloud|réseau\w*|it)|it[\s-]infra\w*|kubernetes|network\s+(engineer\w*|admin\w*)|réseaux|sysadmin|system\s?admin\w*|systems?\s+administrat\w+|systemadministrat\w*|linux|
   it[\s-]?support\w*|it\s+(service|help)\s?desk|helpdesk|service\s?desk|technicien\w*\s+(informatique|support|it)|support\s+(informatique|it|technique))\b""")),
 ("hardware", rx(r"""\b(hardware|embedded|firmware|fpga|asic|vlsi|rtl|soc|semiconductor\w*|silicon|electronics?|elektronik\w*|électronique|elettronic\w*|microelectronics|mikroelektronik|analog\w*|digital\s+(design|ic|verification)|ic\s+design|
   design\s+verification|rf|radio\s?frequency|pcb|photonics?|robot\w*|mechatroni\w*|mécatronique|embarqué\w*|signal\s+processing|lidar|radar|autonomous\s+(driving|vehicle\w*|system\w*)|autonomes\s+fahren|autosar|control\s+systems?|avionics|iot|quantum)\b""")),
 ("software", rx(r"""\b(software\w*|swe|sde|developer\w*|développeu\w*|developpeu\w*|développement\s+(logiciel\w*|web|informatique|full\w*|back\w*|front\w*|mobile|d.applications?|java|python)|entwickler\w*|(web|app|software|frontend|backend|java|python)[\s-]?entwicklung|softwareentwickl\w*|anwendungsentwickl\w*|desarrollador\w*|sviluppat\w+|ontwikkelaar\w*|programista|programist\w*|programmer\w*|programmier\w*|utvecklare|systemutvecklare|udvikler|softwareudvikler|utvikler|
   kehittäjä|ohjelmisto\w*|programação|vývojář|fejlesztő|szoftverfejlesztő|
   full[\s-]?stack|front[\s-]?end|back[\s-]?end|web\s+dev\w*|webdev\w*|mobile\s+(dev\w*|engineer\w*|app\w*)|ios|android|flutter|react(\s?native|\.?js)?|angular|node\.?js|typescript|javascript|java|python|kotlin|golang|rust|scala|php|ruby|\.net|dotnet|sap\s+abap|abap|salesforce\s+dev\w*|low[\s-]?code|
   ingénieur\w*\s+logiciel\w*|génie\s+logiciel|qa\s+(engineer\w*|automation|tester|intern|analyst)|quality\s+assurance\s+engineer|test\s+automation|automated\s+testing|software\s?test\w*|testautomatis\w*|computer\s+science|informatik\w*|wirtschaftsinformatik\w*|informatica|informática|informatique|informatyk\w*|computer\s+graphics|graphics\s+(engineer|programm)\w*|game\s?(play)?\s?(programm\w*|dev\w*|engineer\w*)|gameplay|compiler\w*|blockchain|web3|simulation\s+software|forward\s+deployed|
   (technical|solutions?|implementation|integration)\s+engineer\w*|it[\s-](engineer\w*|consult\w*|berat\w*|trainee\w*|project\w*|projekt\w*|intern\w*|praktik\w*|management|business|analyst|developer|solutions?|applications?|specialist\w*|graduate\w*|systems?|operations?|stage|werkstudent\w*|student\w*)|(intern\w*|trainee|stage|stagiaire|stagiair|praktik\w+|werkstudent\w*|working\s+student|graduate|student|alternan\w+)[\s:,–-]+(\(?[mwfdhx/|*\s]+\)?[\s:,–-]+)?it|sap(\s+\w+)?\s+(consult\w*|berat\w*)|rpa|erp|crm\s+dev\w*)\b|\bc\+\+|\bc\#|\.net\b|\bdév\b|\bdev\b""")),
 ("product-design", rx(r"""\b(product\s+(manage\w*|owner|design\w*|analyst|operations|intern\w*|marketing\s+manager)|produktmanage\w*|product\s?management|chef\s+de\s+produit\s+(digital|tech|data)|ux\w*|ui|ui/ux|ux/ui|user\s+(experience|research\w*|interface)|interaction\s+design\w*|scrum\s+master|agile|technical\s+(writ\w+|product|program\w*)|digital\s+product)\b""")),
]
# Words that turn a match into a non-tech job.
NOT_TECH = rx(r"""\b(sales|staffing|marke|media|vertrieb\w*|commercial\w*|verkauf\w*|business\s+develop\w*|développement\s+commercial|account\s+(manager|executive)|marketing|social\s+media|content|copywrit\w*|communication\w*|kommunikation\w*|comms|seo|sea|influencer|brand\w*|
  hr|human\s+resources|ressources\s+humaines|rh|people|personal\w*|payroll|legal|juris\w*|jurid\w*|recht\w*|law|compliance|tax|audit\w*|accounting|accountant|account|buchhalt\w*|comptab\w*|controlling|controller|finance|finanz\w*|financ\w*|treasury|m&a|private\s+equity|investment\w*|insurance|actuar\w*|
  procurement|purchas\w*|einkauf\w*|achats?|supply\s+chain|logisti\w*|warehouse|lager\w*|customer\s+(success|service|support|care|experience)|kundenservice|event\w*|office|assistant\s+manager|facility|construction|civil|bauingenieur\w*|bauleit\w*|btp|architecte|architektur|interior|fashion|textile|garment|
  mechanical|maschinenbau|mécanique|chemi\w+|clinical|medical|nurs\w*|pharma\w*|patient|lab|laborat\w*|biolog\w*|food|kitchen|chef(?!\s+de\s+(projet|produit))|hotel|retail|store|shop|vendeur\w*|cashier|driver|electrician|elektriker\w*|elektroniker\w*|mechaniker\w*|mechatroniker\w*|welder|maintenance|manufacturing|fertigung\w*|produktion\w*|production|
  sustainab\w*|esg|environment\w*|energy\s+manag\w*|translat\w*|locali[sz]ation|journalis\w*|editor\w*|video\w*|photo(?!nic)\w*|graphic\s+design\w*|graphiste|motion|audiovis\w*|3d\s+artist|artist\w*|animator|real\s+estate|immobil\w*|policy|public\s+affairs|
  data\s+(entry|center|centre|protection|privacy|labell?ing|annotat\w*)|datacenter|datenschutz\w*|research\s+assistant|community|partnership\w*|e-?commerce|growth|strategy|stratégie|stratégique)\b""")
# Strong tech signals that survive NOT_TECH ("Data Analyst Intern - Finance", "Software Engineer Intern, Payments & Sales").
STRONG = rx(r"""\b(software\w*|data\s?(scien\w+|engineer\w*|analy(st\w*|tics))|machine\s+learning|ml\s+engineer\w*|ai\s+(engineer\w*|research\w*|scientist|developer|automation)|(full|front|back)[\s-]?(stack|end)\w*|web\s?dev\w*|développeu\w*|developer\w*|entwickler\w*|devops|cyber\w*|quant\w*|embedded|firmware|fpga|asic|programm(er|ier)\w*|product\s+(owner|design\w*)|ux\w*|computer\s+vision|computer\s+science|informatik\w*|robotics)\b""")
HARD_NOT = rx(r"\b((master|stamm)[\s-]?(data|daten)\w*|data\s+administration|client\s+operations|r[ée]seaux\s+sociaux|vid[ée]o\w*|merchandis\w*|animation|software\s+sales|costing|travel|h[ôo]tel\w*|lean|kundenbetreuung|sales\s+(rep\w*|develop\w*|exec\w*|intern\w*)|business\s+develop\w*|développement\s+commercial|data\s+(entry|cent(er|re)|protection|privacy)|datacenter|datenschutz\w*|recht\w*|legal|law|jurist\w*|customer\s+success|social\s+media|artist\w*|sales\s+engineer\w*|vertrieb\w*|commercial\w*|real\s+estate\s+develop\w*|property\s+develop\w*|developer\s+(relations|marketing)|electrician|elektroniker\w*|mechatroniker\w*|architektur)\b")

def role_type(t, emp=""):
    if BAD.search(t): return None
    if THESIS.search(t): return "thesis"
    if WORKSTUD.search(t): return "working-student"
    if APPR.search(t): return "apprenticeship"
    if INTERN.search(t): return "internship"
    if STAGE.search(t) and not STAGE_BAD.search(t): return "internship"
    if VIE.search(t): return "graduate"
    if GRAD.search(t): return "graduate"
    if re.fullmatch(r"intern(ship)?|stage|stage de fin d'études", emp.strip(), I): return "internship"
    return None

def field(t):
    if HARD_NOT.search(t): return None
    if NOT_TECH.search(t) and not STRONG.search(t): return None
    hits = [(m.start(), n, k) for n, (k, r) in enumerate(FIELDS) if (m := r.search(t))]
    return min(hits)[2] if hits else None      # the first tech term in the title decides

YEAR = re.compile(r"(?<!\d)(20[12]\d)(?!\d)|(?<![\d.])(2[4-9])\s?/\s?(2[5-9])(?!\d)")
def years(t):
    out = set()
    for a, b, c in YEAR.findall(t):
        if a: out.add(int(a))
        if b: out |= {2000 + int(b), 2000 + int(c)}
    return out
