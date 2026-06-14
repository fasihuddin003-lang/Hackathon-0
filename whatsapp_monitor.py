import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "Tier_01_Bronze"))
sys.path.insert(0, os.path.dirname(__file__))

from Watchers.whatsapp_watcher import WhatsAppWatcher

w = WhatsAppWatcher()
ok = w.connect()
if ok:
    w.watch()
