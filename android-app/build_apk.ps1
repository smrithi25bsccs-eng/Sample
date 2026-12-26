# Build and sign the KindnessKarma Android APK using the local Android SDK tools.
# Run from any directory: powershell -ExecutionPolicy Bypass -File android-app\build_apk.ps1
$ErrorActionPreference = 'Continue'
$appDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $appDir

$javaHome = 'C:\Program Files\Android\Android Studio\jbr'
$env:JAVA_HOME = $javaHome
$env:Path = "$javaHome\bin;$env:Path"
$sdk = "$env:LOCALAPPDATA\Android\Sdk"
$bt = "$sdk\build-tools\36.0.0"
$plat = "$sdk\platforms\android-37.0\android.jar"

Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path build\compiled_res, build\gen, build\obj, build\dex, build\apk | Out-Null

& "$bt\aapt2.exe" compile --dir app\src\main\res -o build\compiled_res\resources.zip
if ($LASTEXITCODE -ne 0) { throw 'aapt2 compile failed' }

& "$bt\aapt2.exe" link `
  -o build\apk\app-unsigned-unaligned.apk `
  -I $plat `
  --manifest app\src\main\AndroidManifest.xml `
  --java build\gen `
  -A app\src\main\assets `
  --min-sdk-version 26 `
  --target-sdk-version 35 `
  --version-code 5 `
  --version-name "1.0.4" `
  --auto-add-overlay build\compiled_res\resources.zip
if ($LASTEXITCODE -ne 0) { throw 'aapt2 link failed' }

$javaSources = @(Get-ChildItem app\src\main\java -Recurse -Filter *.java | ForEach-Object { $_.FullName.Substring((Get-Location).Path.Length + 1) })
& "$javaHome\bin\javac.exe" --release 17 -classpath $plat -d build\obj `
  build\gen\com\kindnesskarma\app\R.java @javaSources
if ($LASTEXITCODE -ne 0) { throw 'javac failed' }

$classes = Get-ChildItem build\obj -Recurse -Filter *.class | ForEach-Object { $_.FullName.Substring((Get-Location).Path.Length + 1) }
& "$bt\d8.bat" --release --output build\dex --lib $plat @classes
if ($LASTEXITCODE -ne 0) { throw 'd8 failed' }

python -c "import zipfile; z=zipfile.ZipFile('build/apk/app-unsigned-unaligned.apk','a',zipfile.ZIP_DEFLATED); z.write('build/dex/classes.dex','classes.dex'); z.close()"
if ($LASTEXITCODE -ne 0) { throw 'dex injection failed' }

& "$bt\zipalign.exe" -f -p 4 build\apk\app-unsigned-unaligned.apk build\apk\app-unsigned.apk
if ($LASTEXITCODE -ne 0) { throw 'zipalign failed' }

if (!(Test-Path debug.keystore)) {
  & "$javaHome\bin\keytool.exe" -genkeypair -v -keystore debug.keystore `
    -storepass android -alias androiddebugkey -keypass android -keyalg RSA `
    -keysize 2048 -validity 10000 `
    -dname "CN=KindnessKarma, OU=Dev, O=KindnessKarma, L=City, S=State, C=IN"
  if ($LASTEXITCODE -ne 0) { throw 'keytool failed' }
}

& "$bt\apksigner.bat" sign --ks debug.keystore --ks-pass pass:android --key-pass pass:android `
  --out build\apk\KindnessKarma-1.0.4.apk build\apk\app-unsigned.apk 2>$null
if ($LASTEXITCODE -ne 0) { throw 'apksigner sign failed' }

& "$bt\apksigner.bat" verify --print-certs build\apk\KindnessKarma-1.0.4.apk 2>$null
if ($LASTEXITCODE -ne 0) { throw 'apksigner verify failed' }

$target = Join-Path (Split-Path -Parent $appDir) 'apk\KindnessKarma-1.0.4.apk'
Copy-Item build\apk\KindnessKarma-1.0.4.apk $target -Force
Get-Item $target | Select-Object FullName, Length
