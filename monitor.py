import sys
from pathlib import Path

class AccessMonitor:
    """Records every file opened while recording is switch on."""
    
    def __init__(self):
        self.recording = False
        self.opened = []
        sys.addaudithook(self._hook)   # Install the camera (permanent!)
        
    def _hook(self, event, args):
        #Python call this for EVERY audited event, so keep it tidy and fast
        if self.recording and event == "open" and isinstance(args[0], str):
            self.opened.append(args[0])
            
    def start(self):
        self.opened = []
        self.recording = True
        
    def stop(self) -> list[Path]:
        self.recording = False
        return [Path(p).resolve() for p in self.opened]
        