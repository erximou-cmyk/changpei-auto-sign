
#define MyAppName "长佩文学自动签到"
#define MyAppVersion "1.2.0"
#define MyAppPublisher "erximou-cmyk"
#define MyAppExeName "ChangpeiAutoSign.exe"

[Setup]
AppId={{A8D4F8C1-2B73-4C91-9E62-71A0B35C1200}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={localappdata}\Programs\ChangpeiAutoSign
DefaultGroupName={#MyAppName}

OutputDir=dist\release
OutputBaseFilename=ChangpeiAutoSign-v{#MyAppVersion}-Setup

Compression=lzma2
SolidCompression=yes
WizardStyle=modern

PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

UninstallDisplayName={#MyAppName}
UninstallDisplayIcon={app}\ChangpeiAutoSign.exe

CloseApplications=yes
RestartApplications=no

[Languages]
Name: "chinesesimp"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "创建桌面快捷方式"; GroupDescription: "快捷方式："; Flags: unchecked

[Files]
Source: "dist\ChangpeiAutoSign\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\长佩文学自动签到"; Filename: "{app}\ChangpeiAutoSign.exe"
Name: "{autodesktop}\长佩文学自动签到"; Filename: "{app}\ChangpeiAutoSign.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\ChangpeiAutoSign.exe"; Description: "立即启动长佩文学自动签到"; Flags: postinstall nowait skipifsilent
