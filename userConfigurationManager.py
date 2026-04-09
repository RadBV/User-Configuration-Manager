
testSettings = {
    'theme': 'dark', 
    'notifications': 'enabled', 
    'volume': 'high'
    }

def addSettings(settings, newSetting):
    key = newSetting[0].lower()
    value = newSetting[1].lower()
    if not settings.get(key) == None:
        return f"String '{key}' already exists! Cannot add a new setting with this name."
    
    settings[key] = value
    return f"Setting '[{key}]' added with value '{value}' successfully!"

def updateSettings(settings, updatedSetting):
    key = updatedSetting[0].lower()
    value = updatedSetting[1].lower()
    if settings.get(key) == None:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    
    settings[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"

def deleteSetting(settings, key):
    lowerKey = key.lower()
    if settings.get(lowerKey) == None:
        return "Setting not found!"
    
    del settings[lowerKey]
    return f"Setting '{lowerKey}' deleted successfully!"

def viewSettings(settings):
    if len(list(settings)) == 0:
        return "No settings available."
    
    settingsMessage = "Current User Settings:\n"
    
    for key, value in settings.items():
        settingsMessage += f"{key.title()}: {value}\n"
    
    return settingsMessage
