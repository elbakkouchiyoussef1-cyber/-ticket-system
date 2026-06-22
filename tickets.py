import json
import os
from datetime import datetime

def tickets_laden():
    if not os.path.exists('tickets.json'):
        return []
    with open('tickets.json', 'r', encoding="utf-8") as f:
        return json.load(f)

def tickets_speichern(tickets):
    with open('tickets.json','w', encoding="utf-8") as f:
        json.dump(tickets, f, ensure_ascii=False, indent=2)

def ticket_erstellen(titel,beschreibung,prioritaet):
    tickets = tickets_laden()
    neue_id = len(tickets) + 1
    ticket = {
        'id': neue_id,
        'titel': titel,
        'beschreibung': beschreibung,
        'prioritaet': prioritaet,
        'status': 'offen',
        'erstellt': datetime.now().strftime('%d.%m.%Y %H:%M'),
        'notiz': []
    }
    tickets.append(ticket)
    tickets_speichern(tickets)
    return neue_id

