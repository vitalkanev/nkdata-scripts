import sys
import re
from _common import *

url_events = "https://data.ninjakiwi.com/btd6/events"

def pretty_eventtype (event):
	match event:
		case 'ct':               return "CT"
		case 'bossBloon':        return "Boss"
		case 'raceEvent':        return "Race"
		case 'odysseyEvent':     return "Odyssey"
		case 'bossRush':         return "Boss Rush"
		case 'socialseason':     return "Social Season"
		case 'collectableEvent': return "Collection Event"
		case 'holidaySkin':      return "Menu Skin"

def return_if_url (url, evtype):
	def evscript (x):
		match x:
			case 'bossBloon':    return "bosses.py"
			case 'raceEvent':    return "races.py"
			case 'odysseyEvent': return "odysseys.py"
			case 'ct':           return 'ct.py'

	if url != None:
		event_id = re.sub(r'^.*id=', '', url)
		return "\n\t{}More info:{} $ python {} {}".format(color_bold, color_reset, evscript(evtype), event_id)
	else:
		return ''

def print_help ():
	print("""Use this script to display current and upcoming events
from Bloons TD 6, a video game developed and presented by Ninja Kiwi.

No arguments are supported by this script. Just execute this script
with no arguments to see the list.

This script is not affiliated with Ninja Kiwi and/or their partners.
Script developed by vitalkanev
""")

def list_events ():
	events = load_json_url(url_events)

	for a in events["body"]:
		print("{}[{}]{} {} {}({}){}{}\n\t{} - {}".format(
			color_lightblack,
			pretty_eventtype(a['type']),
			color_reset,
			a['name'],
			color_lightblack,
			a['id'],
			color_reset,
			return_if_url(a['url'], a['type']),
			pretty_event_time(a['start']),
			pretty_event_time(a['end'])
		))

if __name__ == "__main__":
	if sys.argv[1:] == ["help"] or sys.argv[1:] == ["--help"] or sys.argv[1:] == ["-?"] or sys.argv[1:] == ["-h"] or sys.argv[1:] == ["?"]:
		print_help()
	elif len(sys.argv) == 1:
		list_events()
else:
	print("Can't import this script as module.")
	sys.exit(40)
