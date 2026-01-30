# ReViX-skills

English | [中文](./README.zh.md)

Skills shared by ReViX for improving daily work efficiency with Claude Code.

## Prerequisites

- Node.js environment installed
- Ability to run `npx bun` commands

## Installation

### Quick Install (Recommended)

```bash
npx skills add Cypherrr0/ReViX-skills
```

### Register as Plugin Marketplace

Run the following command in Claude Code:

```bash
/plugin marketplace add Cypherrr0/ReViX-skills
```

### Install Skills

**Option 1: Via Browse UI**

1. Select **Browse and install plugins**
2. Select **ReViX-skills**
3. Select the plugin(s) you want to install
4. Select **Install now**

**Option 2: Direct Install**

```bash
# Install specific plugin
/plugin install mock-creator@ReViX-skills
```

**Option 3: Ask the Agent**

Simply tell Claude Code:

> Please install Skills from github.com/Cypherrr0/ReViX-skills

### Available Plugins

| Plugin | Description | Skills |
|--------|-------------|--------|
| **mock-creator** | Evidence-grounded mock exam question generation | [mock-creator](#mock-creator) |

## Update Skills

To update skills to the latest version:

1. Run `/plugin` in Claude Code
2. Switch to **Marketplaces** tab (use arrow keys or Tab)
3. Select **ReViX-skills**
4. Choose **Update marketplace**

You can also **Enable auto-update** to get the latest versions automatically.

## Available Skills

### mock-creator

Build evidence-grounded mock exam questions with a collector->analyst+aligner->grounder->generator->validator pipeline.
