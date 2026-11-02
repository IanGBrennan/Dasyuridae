CKAN Bulk Download
------------------

Search of all datasets bpa_208aa9f1_20260517T1032

Bulk download package generated: 2026-05-17T10:32:28.022958+0000
Number of Organizations        : 1
Number of Packages             : 49
Number of Resources            : 281
Total Space required           : 21.07 GiB 
Total Size (bytes)             : 22622078582

This archive and associated scripts have been generated to assist
with the downloading of files from the Bioplatforms Australia Data Portal.

This archive contains the following files:

download.py:
Python 3 script, which when executed will download the files,
and then checksum them.  This script is cross platform and is supported
on Linux / MacOS / Windows hosts. Requires the `requests` module.

download.ps1:
Windows PowerShell script, which when executed will download the files,
and then checksum them. There are no dependencies other than PowerShell.

download.sh:
UNIX shell script, which when executed will download the files,
and then checksum them. This is supported on any Linux or MacOS/BSD
system, so long as `curl` is installed.

Before running either of these scripts, please set the CKAN_API_TOKEN
environment variable.

You need to create your API TOKEN within the data portal and copy/save it.
You then use this token whenever you wish to download
data from the data portal.

You can create your API Token by browsing to:
https://data.bioplatforms.com/user/ianbrennan, and clicking the API Tokens tab.
Enter a name for your token, then click "Create API Token".

The API key of the format:
xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
is now obsolete, and you should use the instructions above to 
create your new API token.
 
To set the environment variable in Linux/MacOS/Unix, use:
export CKAN_API_TOKEN=xxxxxxxxxxxxxxxxxxx

On Microsoft Windows, within Powershell, use:
$env:CKAN_API_TOKEN="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"


organization_metadata folder:
Contains metadata spreadsheets as CSV for all organizations owning the
selected data resources (files).

package_metadata folder:
Contains metadata spreadsheets as CSV for all selected data packages, grouped
by the type of package (schema). Each data package will contain one or more
resources. This metadata is an amalgamation of all metadata, including
sample contextual metadata and processing metadata.

resource_metadata folder:
Contains metadata spreadsheets as CSV for all selected data resources (files).

QUERY.txt:
Text file which contains metadata about the download results and the original
query

MEMBERSHIPS.txt:
Text file which contains information about the organization memberships
you hold and those required to access these datasets

OPTIONAL.txt:
(when present) Text file which contains information about the process
to download any files considered optional.

tmp folder:
This folder contains files required by the download scripts. Its
contents can be ignored.


Note all CSV files are encoded as UTF-8 with a Byte Order Mark (BOM) to
enable character set detection by recent versions of Microsoft Excel.
