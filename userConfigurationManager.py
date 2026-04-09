
testSettings = {
    'theme': 'dark', 
    'notifications': 'enabled', 
    'volume': 'high'
    }

def addSettings(setting, newSetting):
    pass

def updateSettings(setting, updatedSetting):
    pass

def deleteSetting(settings, key):
    pass

def viewSettings(settings):
    if len(list(settings)) == 0:
        return "No settings available."
    
    settingsMessage = "Current User Settings: \n"
    
    for key, value in settings.items():
        settingsMessage += f"{key.title()}: {value}\n"
    
    return settingsMessage

print(viewSettings({}))