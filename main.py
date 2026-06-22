import tickets
from tickets import tickets_laden

print("======================= T-TICKET-SYSTEM =======================\n"
      "[1] Neues Ticket erstellen\n"
      "[2] Alle Tickets anzeigen\n"
      "[3] Offene Tickets anzeigen\n"
      "[4] Ticket-Details anzeigen\n"
      "[5] Status ändern\n"
      "[6] Notiz hinzufügen\n"
      "[0] Beenden\n"
      "============================================================")

while True:
    auswahl = int(input("Auswahl: "))

    if auswahl == 1:
        tickets.ticket_erstellen(
            titel=str(input("Ticket titel:")),
            beschreibung=str(input("Beschreibung: ")),
            prioritaet=str(input("Prioritaet: ")),
        )
    elif auswahl == 2:
        alle_tickets = tickets.tickets_laden()
        print("\n=================== ALLE TICKETS ===================")
        for ticket in alle_tickets:
            print(ticket)
        print("====================================================")

    elif auswahl == 3:
        ticket_offen = False
        print("\n=================== OFFENE TICKETS ====================")
        for ticket in tickets_laden():
            if  ticket.get('status') == 'offen':
                print(ticket)
                ticket_offen = True
        if not ticket_offen :
            print("\n Kein Offene Tickets gefunden")
            print("=====================================================")

    elif auswahl == 4:
        ticket_found=False
        Tickets_ID=int(input('Was ist das Ticket ID? :'))
        print(f"\n=================== TICKETS  ID : {Tickets_ID} ====================")
        for ticket in tickets_laden():
            if ticket.get('id') == Tickets_ID:
                print(ticket)
                ticket_found = True
        if not ticket_found :
            print('Ticket ID not found')
            print("=====================================================")

    elif auswahl == 5:
        ticket_found=False
        Ticket_selector=int(input(' Geben Sie ID Ticket zur Ängderung :'))
        print(f"\n=================== TICKET Ausgewählt : {Ticket_selector} ====================")
        user_input=str(input('Geben Sie Neues Status: '))
        for ticket in tickets_laden():
            if ticket.get('id') == Ticket_selector:
                ticket.update({'status': user_input})
                print(ticket)
                ticket_found = True
        if not ticket_found :
            print('Ticket ID not found')
            print("======================================================")

    elif auswahl == 6:
        ticket_found=False
        Ticket_selector=int(input('Geben Sie ID Ticket um Notiz hinzufügen: '))
        print(f"\n=================== TICKET Ausgewählt : {Ticket_selector} ====================")
        user_input=str(input('Schreiben Sie hier Ihre Notiz.: '))
        for ticket in tickets_laden():
            if ticket.get('id') == Ticket_selector:
                ticket.update({'notiz': user_input})
                print(ticket)
                ticket_found = True
        if not ticket_found :
            print('Ticket ID not found')
            print("==================================================")

    elif auswahl == 7:
        print("Programm wird beendet")
    break