@ECHO OFF

pushd %~dp0

if "%1" == "" goto help

if /i "%1" == "help" (
    :help
    echo Please use `make ^<target^>` where ^<target^> is one of
    echo   html       to make standalone HTML files
    goto :end
)

if /i "%1" == "html" (
    sphinx-build -b html -d build/doctrees source build/html
    goto :end
)

:end
popd