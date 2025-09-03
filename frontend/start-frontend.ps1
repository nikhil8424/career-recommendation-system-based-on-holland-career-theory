#!/usr/bin/env powershell

# Set environment variable to suppress Node.js deprecation warnings
$env:NODE_OPTIONS = "--no-deprecation"

# Start the React development server
npm start
