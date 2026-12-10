# Default option is to run build, like a Makefile
param(
    [string]$Task = "build",
    [string]$additional_args = "--standalone"
)

$buildProject = {
    Write-Host "Building teal.rpc..."

    $argsArray = $additional_args -split " "


    python -m nuitka --show-progress --assume-yes-for-downloads --python-flag="-m" @argsArray src/tealfm-rpc
}

$cleanBuild = {
    Write-Host "Cleaning..."
    Remove-Item -Recurse -Force teal.rpc.exe, ./tealfm-rpc.build/, ./tealfm-rpc.dist/, ./tealfm-rpc.onefile-build/
}

switch ($Task.ToLower()) {
    "build" {
        & $buildProject
        break
    }
    "clean" {
        & $cleanBuild
        break
    }
    default {
        Write-Host "Unknown task: $Task" -ForegroundColor Red
        Write-Host "Available tasks: build, clean"
        break
    }
}