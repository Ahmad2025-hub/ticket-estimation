#!/usr/bin/env bash

# ABSTRACT: Upload GitLab exported issues CSV file to production server for loading tickets.
#
# USAGE: upload-scripts.sh <path-to-exported-issues-csv>

ticket_file="$1"

scp "$ticket_file" root@beta2.schmiednet.de:~/ticket-estimation/tickets.csv
