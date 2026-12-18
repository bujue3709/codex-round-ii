$ErrorActionPreference='Stop'
Add-Type -Name CursorApi -Namespace LocalTheme -MemberDefinition @"
[System.Runtime.InteropServices.DllImport("user32.dll",CharSet=System.Runtime.InteropServices.CharSet.Unicode)] public static extern System.IntPtr LoadImage(System.IntPtr h,string path,int type,int w,int height,int flags);
[System.Runtime.InteropServices.DllImport("user32.dll")] public static extern bool SystemParametersInfo(int a,int b,System.IntPtr c,int d);
"@
$dir="$env:LOCALAPPDATA\CodexBibataV2"
New-Item -ItemType Directory -Force $dir | Out-Null
$names='Arrow Help AppStarting Wait Crosshair IBeam NWPen No SizeNS SizeWE SizeNWSE SizeNESW SizeAll UpArrow Hand Pin Person'.Split(' ')
$files=foreach($n in $names){
 $f=Get-ChildItem "$PSScriptRoot\Codex\$n.*"
 if(!$f){throw $n}
 Copy-Item $f.FullName $dir -Force
 $path=Join-Path $dir $f.Name
 foreach($s in 32,40,48,56,64,80,96,128){if([IntPtr]::Zero -eq [LocalTheme.CursorApi]::LoadImage(0,$path,2,$s,$s,16)){throw "$n $s"}}
 $path
}
$key=[Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors',$true)
$backup="$dir\original.xml"
if(!(Test-Path $backup)){
 @(foreach($n in ($names+@('','Scheme Source'))){
 $kind=$null; if($key.GetValueNames() -contains $n){$kind=$key.GetValueKind($n).ToString()}
 [pscustomobject]@{Name=$n;Kind=$kind;Value=$key.GetValue($n,$null,1)}
 }) | Export-Clixml $backup
}
$scheme=$key.CreateSubKey('Schemes')
$scheme.SetValue('Codex Round II',($files -join ','),2)
for($i=0;$i -lt 17;$i++){$key.SetValue($names[$i],$files[$i],2)}
$key.SetValue('','Codex Round II',1)
$key.SetValue('Scheme Source',1,4)
$key.Flush()
if(![LocalTheme.CursorApi]::SystemParametersInfo(87,0,0,0)){throw 'Reload failed'}
$key.GetValue('')
@($names | Where-Object {Test-Path $key.GetValue($_)}).Count



