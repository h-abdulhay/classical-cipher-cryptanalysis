; Inno Setup skripti - Kriptotahlil o'rnatuvchisi
; Avval build.bat ni ishga tushirib dist\Kriptotahlil.exe ni yasang,
; so'ng bu faylni Inno Setup (jrsoftware.org) da oching va Compile (Ctrl+F9) bosing.
; Natija: Output\Kriptotahlil_Setup.exe

#define MyAppName "Kriptotahlil"
#define MyAppVersion "1.0"
#define MyAppPublisher "Abdulxay Xakimov (TATU)"
#define MyAppExeName "Kriptotahlil.exe"

[Setup]
AppId={{B7A3C1E2-5D4F-4A6B-9C8E-1F2A3B4C5D6E}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir=Output
OutputBaseFilename=Kriptotahlil_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "desktopicon"; Description: "Ish stoliga yorliq yaratish"; GroupDescription: "Qo'shimcha:"

[Files]
Source: "dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\{#MyAppName} ni o'chirish"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Kriptotahlil ni ishga tushirish"; Flags: nowait postinstall skipifsilent
