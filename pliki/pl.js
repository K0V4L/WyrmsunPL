// Polskie tłumaczenie tekstów składanych przez silnik gry.
// Zwraca tekst bez zmian, gdy wybrany jest inny język.

var LABELS = {
	"Name": "Nazwa", "Civilization": "Cywilizacja", "Civilizations": "Cywilizacje", "Civilization Group": "Grupa cywilizacji",
	"Faction": "Frakcja", "Factions": "Frakcje", "Class": "Klasa", "Description": "Opis", "Quote": "Cytat", "Background": "Tło",
	"Notes": "Uwagi", "Effects": "Efekty", "Costs": "Koszty", "Stats": "Statystyki", "Type": "Typ", "Deities": "Bóstwa",
	"Level": "Poziom", "Trait": "Cecha", "Traits": "Cechy", "Author": "Autor", "Color": "Kolor", "Default Color": "Domyślny kolor",
	"Available For": "Dostępne dla", "Conditions": "Warunki", "Set": "Zestaw", "Magic Level": "Poziom magii",
	"Native Sapients": "Rodzime ludy rozumne", "Native Fauna": "Rodzima fauna", "Develops From": "Rozwija się z",
	"Develops To": "Rozwija się w", "Pantheon": "Panteon", "Homeworld": "Ojczysty świat", "Rank": "Ranga", "Domains": "Domeny",
	"Cultural Names": "Nazwy w kulturach", "Spells": "Czary", "Acquired Abilities": "Zdobyte zdolności",
	"Start Year": "Rok początkowy", "End Year": "Rok końcowy", "Dynasty": "Dynastia", "Father": "Ojciec", "Mother": "Matka",
	"Children": "Dzieci", "Objectives": "Cele", "Rewards": "Nagrody", "Hint": "Wskazówka", "Map": "Mapa", "World": "Świat",
	"Highest Completed Difficulty": "Najwyższy ukończony poziom trudności", "Stored": "W magazynie", "Income": "Dochód",
	"Processing Bonus": "Premia do przetwarzania", "Sell Price": "Cena sprzedaży", "Buy Price": "Cena zakupu", "Demand": "Popyt",
	"Until Cycle": "Do cyklu", "Population": "Ludność", "Progress": "Postęp", "File": "Plik", "Players": "Gracze", "Size": "Rozmiar",
	"Encyclopedia": "Encyklopedia", "Requirements": "Wymagania", "Error": "Błąd", "Species": "Gatunek", "Publication Year": "Rok publikacji",
	"Conversion Rate": "Kurs przeliczania", "Reward": "Nagroda", "Quests": "Zadania"
}

var MONTHS = {
	"January": "styczeń", "February": "luty", "March": "marzec", "April": "kwiecień", "May": "maj", "June": "czerwiec", "July": "lipiec",
	"August": "sierpień", "September": "wrzesień", "October": "październik", "November": "listopad", "December": "grudzień",
	"Monday": "poniedziałek", "Tuesday": "wtorek", "Wednesday": "środa", "Thursday": "czwartek", "Friday": "piątek",
	"Saturday": "sobota", "Sunday": "niedziela"
}

var PLURALS = {
	"Archers": "łucznicy",
	"archers": "łucznicy",
	"Clerics": "klerycy",
	"Swordsmen": "miecznicy",
	"Axefighters": "topornicy",
	"Miners": "górnicy",
	"Smithies": "kuźnie",
	"Yale Riders": "jeźdźcy yale'ów",
	"Ballistas": "balisty",
	"Ballista Warships": "okręty z balistą",
	"Ballista Towers": "wieże z balistą",
	"Guards": "gwardziści",
	"Scouts": "zwiadowcy",
	"Towers": "wieże",
	"towers": "wieże",
	"Kregars": "kregarowie",
	"Ritars": "ritarowie",
	"Spearmen": "włócznicy",
	"Eralas": "eralowie",
	"Farms": "farmy",
	"farms": "farmy",
	"Docks": "przystanie",
	"buildings": "budynki",
	"Carpenter's Shops": "warsztaty cieśli",
	"Impalers": "nabijacze",
	"War Machines": "machiny wojenne",
	"Shamans": "szamani",
	"Lumber Mills": "tartaki",
	"Fugla Forges": "kuźnie Fugla",
	"Horse Riders": "jeźdźcy",
	"ranged units": "jednostki dystansowe",
	"Markets": "targi",
	"Longships": "długie okręty",
	"strongholds": "twierdze",
	"Strongholds": "twierdze",
	"priests": "kapłani",
	"ships": "statki",
	"siege engines": "machiny oblężnicze",
	"Cogs": "kogi",
	"Knights": "rycerze",
	"organic military units": "żywe jednostki wojskowe",
	"cavalry": "kawaleria",
	"infantry": "piechota",
	"guard towers": "wieże strażnicze",
	"Guard Towers": "wieże strażnicze",
	"Bastions": "bastiony",
	"Gryphon Riders": "jeźdźcy gryfów",
	"swordwielders": "miecznicy",
	"melee infantry": "piechota walcząca wręcz",
	"sword infantry": "piechota z mieczami",
	"Skutans": "skutani",
	"Catapults": "katapulty",
	"Warships": "okręty wojenne",
	"horse cavalry": "kawaleria konna",
	"workers": "robotnicy",
	"Catapult Towers": "wieże z katapultą",
	"Thieves": "złodzieje",
	"Dwarves": "krasnoludy",
	"Elves": "elfy",
	"Priests": "kapłani",
	"Shooters": "strzelcy",
	"Infantry": "piechota",
	"Cavalry": "kawaleria",
	"Heroes": "bohaterowie",
	"Workers": "robotnicy",
	"Wolves": "wilki",
	"Caravans": "karawany",
	"Shipwrights": "szkutnicy"
}

function on() {
	return qsTr("__wyrmsun_pl__") === "1"
}

function has(o, k) {
	return Object.prototype.hasOwnProperty.call(o, k)
}

// nazwa jednostki, frakcji, technologii itp.; zachowuje znaczniki koloru i łącza
function tn(s) {
	if (s === "") {
		return s
	}
	var m = /^((?:<[^>]*>|~<|\s)*)([\s\S]*?)((?:<\/[^>]*>|~>|\s)*)$/.exec(s)
	if (m && (m[1] !== "" || m[3] !== "")) {
		return m[2] === "" ? s : m[1] + tn(m[2]) + m[3]
	}
	var t = qsTr(s)
	if (t !== s) {
		return t
	}
	if (has(PLURALS, s)) {
		return PLURALS[s]
	}
	if (has(MONTHS, s)) {
		return MONTHS[s]
	}
	var c = [[/ies$/, "y"], [/ves$/, "f"], [/es$/, ""], [/s$/, ""], [/men$/, "man"]]
	for (var i = 0; i < c.length; ++i) {
		if (c[i][0].test(s)) {
			var one = s.replace(c[i][0], c[i][1])
			t = qsTr(one)
			if (t !== one) {
				return t
			}
		}
	}
	m = /^(.*\S) \((.+)\)$/.exec(s)
	if (m) {
		return tn(m[1]) + " (" + tn(m[2]) + ")"
	}
	return s
}

function years(s) {
	return s.replace(/(\d) AD\b/g, "$1 n.e.").replace(/(\d) BC\b/g, "$1 p.n.e.")
}

// wyliczenie nazw lub modyfikatorów rozdzielonych przecinkami
function tv(s) {
	var t = qsTr(s)
	if (t !== s) {
		return t
	}
	return s.split(", ").map(function(p) {
		var m = /^(\d+%?) ([A-Z].*)$/.exec(p)
		if (m) {
			return stat("", m[1], "", m[2])
		}
		return rule(p) || tn(p)
	}).join(", ")
}

function stat(sign, n, pct, name) {
	var m
	if ((m = /^(.+) Income$/.exec(name))) {
		name = "Dochód (" + tn(m[1]) + ")"
	} else if ((m = /^(.+) Processing(?: Bonus)?$/.exec(name))) {
		name = "Przetwarzanie (" + tn(m[1]) + ")"
	} else {
		name = tn(name)
	}
	return name + ": " + sign + n + pct
}

var RULES = [
	[/^([+-])(\d+)(%?) (.+?)( \(Set Bonus\))? for (.+)$/, function(m) { return stat(m[1], m[2], m[3], m[4]) + (m[5] ? " (premia zestawu)" : "") + " – " + tn(m[6]) }],
	[/^([+-])(\d+)(%?) (.+?)( \(Set Bonus\))?$/, function(m) { return stat(m[1], m[2], m[3], m[4]) + (m[5] ? " (premia zestawu)" : "") }],
	[/^(Build|Train|Kill|Destroy) (a|an|the|\d+) (.+?)(?: in (.+?))?( \(\d+\/\d+\))?$/, function(m) {
		var v = { "Build": "Zbuduj", "Train": "Wyszkol", "Kill": "Zabij", "Destroy": "Zniszcz" }[m[1]]
		var n = m[3].split("/").map(tn).join(" lub ")
		return v + ": " + n + (/\d/.test(m[2]) ? " ×" + m[2] : "") + (m[4] ? " (" + tn(m[4]) + ")" : "") + (m[5] || "")
	}],
	[/^(Kill|Recruit|Research|Worship|Buy|Destroy|Delete) (.+?)( \(\d+\/\d+\))?$/, function(m) {
		return { "Kill": "Zabij", "Recruit": "Zwerbuj", "Research": "Zbadaj", "Worship": "Czcij", "Buy": "Kup", "Destroy": "Zniszcz", "Delete": "Usuń" }[m[1]] + ": " + tn(m[2]) + (m[3] || "")
	}],
	[/^Found (?:the )?(.+)$/, function(m) { return "Załóż frakcję: " + tn(m[1]) }],
	[/^Gather (\d+) (.+?)( \(\d+\/\d+\))?$/, function(m) { return "Zbierz: " + tn(m[2]) + " (" + m[1] + ")" + (m[3] || "") }],
	[/^Have (\d+) (.+?)( \(\d+\/\d+\))?$/, function(m) { return "Zgromadź: " + tn(m[2]) + " (" + m[1] + ")" + (m[3] || "") }],
	[/^Bring (.+) to (?:the )?(.+)$/, function(m) { return "Doprowadź: " + tn(m[1]) + ", cel: " + tn(m[2]) }],
	[/^Own the (.+) settlement$/, function(m) { return "Zdobądź osadę: " + tn(m[1]) }],
	[/^(.+) must survive$/, function(m) { return tn(m[1]) + " musi przeżyć" }],
	[/^Gain (\d+) experience$/, function(m) { return "Zyskujesz punkty doświadczenia: " + m[1] }],
	[/^Lose (\d+) experience$/, function(m) { return "Tracisz punkty doświadczenia: " + m[1] }],
	[/^Set experience to (\d+)$/, function(m) { return "Doświadczenie zmienia się na " + m[1] }],
	[/^Gain (\d+) (.+)$/, function(m) { return "Zyskujesz: " + tn(m[2]) + " (" + m[1] + ")" }],
	[/^Lose (\d+) (.+)$/, function(m) { return "Tracisz: " + tn(m[2]) + " (" + m[1] + ")" }],
	[/^Set (.+) to (\d+)$/, function(m) { return tn(m[1]) + ": nowa wartość " + m[2] }],
	[/^Lose (.+)$/, function(m) { return "Utrata cechy: " + tn(m[1]) }],
	[/^Receive the (.+) quest$/, function(m) { return "Otrzymujesz zadanie: " + tn(m[1]) }],
	[/^Complete the (.+) quest$/, function(m) { return "Ukończenie zadania: " + tn(m[1]) }],
	[/^Receive (?:the|a) (.+) (?:character|unit)(?: at (.+?))?(?: for (\d+) cycles)?$/, function(m) {
		return "Otrzymujesz: " + tn(m[1]) + (m[2] ? " (" + tn(m[2]) + ")" : "") + (m[3] ? " na liczbę cykli: " + m[3] : "")
	}],
	[/^Add the (.+) modifier for (\d+) cycles$/, function(m) { return "Modyfikator: " + tn(m[1]) + " (cykle: " + m[2] + ")" }],
	[/^Transform the unit into the (.+) unique$/, function(m) { return "Jednostka zmienia się w: " + tn(m[1]) }],
	[/^Trigger the (.+) dialogue$/, function() { return "Dalszy ciąg wydarzeń" }],
	[/^In (\d+) cycles:$/, function(m) { return "Po " + m[1] + " cyklach:" }],
	[/^Level check \((\d+)\):$/, function(m) { return "Sprawdzian poziomu (" + m[1] + "):" }],
	[/^([\d.,]+)% chance(?: of)?:$/, function(m) { return m[1] + "% szans:" }],
	[/^Restore HP by (.+)$/, function(m) { return "Odzyskanie PŻ: " + m[1] }],
	[/^Restore mana by (.+)$/, function(m) { return "Odzyskanie many: " + m[1] }],
	[/^(.+?) ?dies$/, function(m) { return tn(m[1]) + " – śmierć" }],
	[/^(.+?) ?is removed$/, function(m) { return tn(m[1]) + " odchodzi" }],
	[/^(Any|Random) (.+) unit$/, function(m) { return (m[1] === "Any" ? "Dowolna jednostka: " : "Losowa jednostka: ") + tn(m[2]) }],
	[/^Is in the (.+) age$/, function(m) { return "Epoka: " + tn(m[1]) }],
	[/^Can accept the (.+) quest$/, function(m) { return "Można przyjąć zadanie: " + tn(m[1]) }],
	[/^Completed the (.+) quest$/, function(m) { return "Ukończone zadanie: " + tn(m[1]) }],
	[/^Has the (.+) (character|dynasty|quest|settlement)$/, function(m) {
		return { "character": "Postać: ", "dynasty": "Dynastia: ", "quest": "Aktywne zadanie: ", "settlement": "Osada: " }[m[2]] + tn(m[1])
	}],
	[/^Character (.+) exists$/, function(m) { return "Istnieje postać: " + tn(m[1]) }],
	[/^Unique (.+) can appear$/, function(m) { return "Może się pojawić unikat: " + tn(m[1]) }],
	[/^Is in (?:a given part of )?(?:the )?(.+?)(?: map area)?$/, function(m) { return "Obszar: " + tn(m[1]) }],
	[/^Is on (.+) terrain$/, function(m) { return "Teren: " + tn(m[1]) }],
	[/^Near the (.+) site$/, function(m) { return "W pobliżu: " + tn(m[1]) }],
	[/^Site (.+) is on the map$/, function(m) { return "Na mapie jest: " + tn(m[1]) }],
	[/^Nearby (.+) civilization presence$/, function(m) { return "W pobliżu cywilizacja: " + tn(m[1]) }],
	[/^(.+) neutral faction in territory$/, function(m) { return "Neutralna frakcja na terytorium: " + tn(m[1]) }],
	[/^The current real (?:day of the month|day of the week|month) is (.+)$/, function(m) { return "Prawdziwa data: " + tn(m[1]) }],
	[/^(\d+) (.+?) class (building|unit)s?(?: in (.+))?$/, function(m) { return tn(m[2]) + " ×" + m[1] + (m[4] ? " (" + tn(m[4]) + ")" : "") }],
	[/^(.+?) (civilization group|class upgrade|class building|class unit|faction type|government type|time of day|civilization|faction|upgrade|building|unit|trait|season|variation)( in .+)?$/, function(m) {
		if (!/[<~]/.test(m[1])) {
			return null
		}
		var v = { "civilization group": "Grupa cywilizacji", "class upgrade": "Ulepszenie", "class building": "Budynek", "class unit": "Jednostka", "faction type": "Typ frakcji", "government type": "Ustrój", "time of day": "Pora dnia", "civilization": "Cywilizacja", "faction": "Frakcja", "upgrade": "Ulepszenie", "building": "Budynek", "unit": "Jednostka", "trait": "Cecha", "season": "Pora roku", "variation": "Odmiana" }[m[2]]
		return v + ": " + tn(m[1]) + (m[3] ? " (" + tn(m[3].substr(4)) + ")" : "")
	}],
	[/^(.+) is equipped$/, function(m) { return "Założony przedmiot: " + tn(m[1]) }],
	[/^You have failed the (.+) quest\. ?(.*)$/, function(m) { return "Nie udało się ukończyć zadania „" + tn(m[1]) + "”. " + tl(m[2]) }],
	[/^You have completed the (.+) quest!$/, function(m) { return "Ukończono zadanie „" + tn(m[1]) + "”!" }],
	[/^You have unlocked the (.+) achievement\.$/, function(m) { return "Zdobyto osiągnięcie „" + tn(m[1]) + "”." }],
	[/^(\d+\/\d+) Quests Completed$/, function(m) { return "Ukończone zadania: " + m[1] }],
	[/^(\d+) Opponents?$/, function(m) { return "Przeciwnicy: " + m[1] }],
	[/^Connecting to (.+)\.\.\.$/, function(m) { return "Łączenie z " + m[1] + "..." }],
	[/^The map (width|height) must be at most (.+)\.$/, function(m) { return (m[1] === "width" ? "Szerokość" : "Wysokość") + " mapy może wynosić najwyżej " + m[2] + "." }],
	[/^(.*) ?Dynastic Tree$/, function(m) { return "Drzewo dynastii" + (m[1] !== "" ? ": " + tn(m[1].replace(/ $/, "")) : "") }],
	[/^(.+) Deity Domain$/, function(m) { return "Domena bóstwa: " + tn(m[1]) }],
	[/^(-?[\d,]+) (AD|BC)$/, function(m) { return years(m[0]) }]
]

function rule(s) {
	var m = /^((?:<(?!a )[^>]*>)+)([\s\S]*?)((?:<\/[^>]*>)*)$/.exec(s)
	if (m) {
		var r = rule(m[2])
		return r ? m[1] + r + m[3] : null
	}
	for (var i = 0; i < RULES.length; ++i) {
		m = RULES[i][0].exec(s)
		if (m) {
			var t = RULES[i][1](m)
			if (t !== null) {
				return t
			}
		}
	}
	return null
}

// pojedynczy wiersz
function line(s) {
	if (!/[A-Za-z]/.test(s)) {
		return s
	}
	var t = qsTr(s)
	if (t !== s) {
		return t
	}
	var m = /^((?:<(?!a )[^>]*>|\s|- )+)([\s\S]*)$/.exec(s)
	if (m) {
		return m[1] + line(m[2])
	}
	m = /^([\s\S]*?)((?:<\/(?!a>)[^>]*>|\s)+)$/.exec(s)
	if (m) {
		return line(m[1]) + m[2]
	}
	m = /^((?:<font[^>]*>|~<)?)([A-Z][A-Za-z ]*):((?:<\/font>|~>)?)(?: ([\s\S]*))?$/.exec(s)
	if (m && has(LABELS, m[2])) {
		var v = m[4]
		var out = m[1] + LABELS[m[2]] + ":" + m[3]
		if (v === undefined) {
			return out
		}
		if (m[2] === "Description" || m[2] === "Quote" || m[2] === "Background" || m[2] === "Notes") {
			return out + " " + line(v)
		}
		return out + " " + years(tv(v))
	}
	// etykieta z nazwą w środku, np. "Copper Processing Bonus: +10%"
	m = /^(.+) (Processing Bonus|Conversion Rate): (.+)$/.exec(s)
	if (m) {
		return LABELS[m[2]] + " (" + tn(m[1]) + "): " + m[3]
	}
	t = rule(s)
	if (t !== null) {
		return t
	}
	if (/^[+-]\d/.test(s) || (s.length < 60 && s.indexOf(", ") !== -1)) {
		return tv(s)
	}
	return tn(s)
}

function tl(text) {
	if (text === undefined || text === null || text === "" || !on()) {
		return text
	}
	var s = String(text)
	var t = qsTr(s)
	if (t !== s) {
		return t
	}
	if (s.indexOf("\n\n") !== -1) {
		// akapity mogą mieć własne tłumaczenie
		return s.split("\n\n").map(tl).join("\n\n")
	}
	if (/\n|<br>/.test(s)) {
		return s.split(/(\n|<br>)/).map(function(p) {
			return p === "\n" || p === "<br>" ? p : line(p)
		}).join("")
	}
	return line(s)
}
