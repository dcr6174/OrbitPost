[Setup]
AppId=OrbitPost.Local
AppName=OrbitPost
AppVersion=0.2.0
DefaultDirName={localappdata}\Programs\OrbitPost
DefaultGroupName=OrbitPost
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=OrbitPost-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
[Files]
Source: "..\dist\OrbitPost.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; Flags: ignoreversion
[Icons]
Name: "{group}\OrbitPost"; Filename: "{app}\OrbitPost.exe"
Name: "{autodesktop}\OrbitPost"; Filename: "{app}\OrbitPost.exe"; Tasks: desktopicon
[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked
[Run]
Filename: "{app}\OrbitPost.exe"; Description: "Open OrbitPost"; Flags: nowait postinstall skipifsilent
