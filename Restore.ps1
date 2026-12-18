$ErrorActionPreference='Stop'
$key=[Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors',$true)
foreach($v in (Import-Clixml "$env:LOCALAPPDATA\CodexBibataV2\original.xml")){
 if($null -ne $v.Value -and $v.Kind){$key.SetValue($v.Name,[string]$v.Value,[Microsoft.Win32.RegistryValueKind]$v.Kind)}else{$key.DeleteValue($v.Name,$false)}
}
$key.Flush()
Add-Type -Name RestoreApi -Namespace LocalTheme -MemberDefinition '[System.Runtime.InteropServices.DllImport("user32.dll")] public static extern bool SystemParametersInfo(int a,int b,System.IntPtr c,int d);'
[LocalTheme.RestoreApi]::SystemParametersInfo(87,0,0,0)

