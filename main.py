from pyscript import document

# dictionary with all club info
# stores all information about each school club
# key is the club name, and the value is another dictionary containing club details
club_info = {
    "science club": {
        "name": "Science Club",
        "moderator": "Ms. Jameelyn Maramag",
        "meeting_dates": "Tuesdays (3:00 PM - 4:00 PM)",
        "location": "Room 404",
        "members": "18",
        "category": "Academic"
    },
    "math club": {
        "name": "Math Club",
        "moderator": "Mr. Nichol Gabuya",
        "meeting_dates": "Monday (2:30 PM - 4:30 PM)",
        "location": "Room 404",
        "members": "16",
        "category": "Academic"
    },
    "communication arts club": {
        "name": "Communication Arts Club",
        "moderator": "Ms. Yannis Fernandez",
        "meeting_dates": "Wednesdays & Fridays (3:00 PM - 4:00 PM)",
        "location": "Room 406",
        "members": "23",
        "category": "Academic"
    },
    "social science club": {
        "name": "Social Science Club",
        "moderator": "Mr. Roberto Lim",
        "meeting_dates": "Tues & Thurs (3:00 PM - 4:00 PM)",
        "location": "Room 409",
        "members": "21",
        "category": "Academic"
    },
    "glee club": {
        "name": "Glee Club",
        "moderator": "Mr. Denver Martin",
        "meeting_dates": "Mon & Fri (3:00 PM - 4:30 PM)",
        "location": "HS Music Room",
        "members": "28",
        "category": "Extra-Curricular"
    },
    "dance club": {
        "name": "Dance Club",
        "moderator": "Mr. Alfred Cases",
        "meeting_dates": "Tues (3:00 PM - 4:30 PM)",
        "location": "Theatro Presciosa",
        "members": "27",
        "category": "Extra-Curricular"
    },
    "marching band": {
        "name": "Marching Band",
        "moderator": "Mr. Emilio Alumno",
        "meeting_dates": "Mon, Tues, Wed (3:00 PM - 4:30 PM)",
        "location": "Marching Band Room",
        "members": "42",
        "category": "Extra-Curricular"
    },
    "cadet officer candidate corps": {
        "name": "Cadet Officer Candidate Corps",
        "moderator": "SSgt. Jemima David",
        "meeting_dates": "Wed (2:30 PM - 4:30 PM)",
        "location": "Quadrangle / Theatro Presciosa / 4th Floor Hallway",
        "members": "15",
        "category": "Extra-Curricular"
    },
    "basketball varsity": {
        "name": "Basketball Varsity",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Mon (3:00 PM - 5:00 PM)",
        "location": "Quadrangle",
        "members": "16",
        "category": "Extra-Curricular"
    },
    "volleyball varsity": {
        "name": "Volleyball Varsity",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Wed (3:00 PM - 4:00 PM)",
        "location": "Quadrangle",
        "members": "23",
        "category": "Extra-Curricular"
    }
}

# runs when club is selected
def show_club_info(e):
    # gets dropdown and divs
    sel = document.getElementById("clubSelect")
    club = sel.value
    result_div = document.getElementById("show")
    notes_div = document.getElementById("show2")

    # check if nothing selected
    if not club:
        result_div.innerText = "select club"
        notes_div.innerText = ""
        return

    # gets club data
    info = club_info.get(club)
    if not info:
        result_div.innerText = "No information available."
        notes_div.innerText = ""
        return

    # shows club info
    result_div.innerText = (
        f"Club Name: {info['name']}\n"
        f"Moderator: {info['moderator']}\n"
        f"Meeting Dates: {info['meeting_dates']}\n"
        f"Location: {info['location']}\n"
        f"Members: {info['members']}\n"
        f"Category: {info['category']}"
    )