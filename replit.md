# Callsign PDC Bot

## Overview

This is a Discord bot with full web server capabilities designed for aviation communities to manage pilot callsigns and Pre-Departure Clearance (PDC) communications. The application provides both Discord bot functionality and a comprehensive web interface, facilitating communication between pilots and air traffic controllers through multiple channels.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Framework
- **Discord.py Library**: Built using the discord.py library with command extensions for robust Discord integration
- **Async/Await Pattern**: Utilizes Python's asyncio for handling concurrent Discord events and web requests
- **Command-Based Architecture**: Implements a prefix-based command system (default: "!") for user interactions

### Data Storage
- **Replit Database**: Uses Replit's built-in key-value database for persistent data storage
- **In-Memory State**: Maintains runtime state for active sessions and temporary data

### Channel-Based Communication System
- **PDC Receive Channel**: Read-only channel for pilots to receive clearances
- **Controller Log Channel**: Staff-only channel for administrative notifications and logging
- **Role-Based Access Control**: Implements Discord role verification for different user types (pilots, controllers, staff)

### Web Server Integration
- **Full Web Server**: Comprehensive aiohttp-based web server running on port 5000
- **Professional Homepage**: Styled HTML interface with complete documentation and command reference
- **Health Check Endpoint**: Provides monitoring capabilities for uptime services (/health)
- **API Endpoints**: RESTful JSON API for bot statistics and system monitoring (/api/stats)
- **Security-First Design**: API endpoints expose only safe aggregate data with no sensitive information

### Authentication & Authorization
- **Discord ID-Based Admin Access**: Hardcoded admin user ID for elevated privileges
- **Role-Based Permissions**: Leverages Discord's role system for feature access control
- **Channel-Specific Permissions**: Enforces read/write permissions based on channel configuration

### Error Handling & Logging
- **Graceful Error Recovery**: Implements try-catch blocks for robust error handling
- **Console Logging**: Outputs operational status and debug information
- **User Feedback**: Provides clear error messages to users for invalid operations

## External Dependencies

### Discord Platform
- **Discord API**: Primary interface for bot functionality through discord.py library
- **Discord Intents**: Requires message content and member intents for full functionality
- **Guild/Server Integration**: Operates within Discord servers with proper permissions

### Hosting Infrastructure
- **Replit Platform**: Designed for deployment on Replit with integrated database
- **UptimeRobot Compatibility**: Web server configured for external monitoring services
- **Python Runtime**: Requires Python 3.7+ with asyncio support

### Python Libraries
- **discord.py**: Core Discord bot functionality
- **aiohttp**: Asynchronous HTTP server for keep-alive functionality
- **re**: Regular expression support for text parsing and validation

### Environment Configuration
- **Environment Variables**: Bot token and configuration through environment variables
- **Database Persistence**: Automatic data persistence through Replit's database system
- **Configuration Constants**: Centralized settings for easy customization