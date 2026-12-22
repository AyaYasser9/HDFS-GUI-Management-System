$ErrorActionPreference = "Stop"

$adapter = Get-NetRoute -DestinationPrefix "0.0.0.0/0" |
    Where-Object { $_.NextHop -ne "0.0.0.0" } |
    Sort-Object RouteMetric |
    Select-Object -First 1

$hostIP = Get-NetIPAddress -AddressFamily IPv4 -InterfaceIndex $adapter.InterfaceIndex |
    Where-Object { $_.IPAddress -notlike "169.254.*" } |
    Select-Object -ExpandProperty IPAddress -First 1

if (-not $hostIP) {
    throw "Could not detect Windows host IPv4 address."
}

Write-Host "Detected Windows IP: $hostIP"

$env:HDFS_DATANODE_HOST = $hostIP

docker compose up -d --force-recreate

if ($LASTEXITCODE -ne 0) {
    throw "Docker Compose failed."
}
