



# AiStudio

Module to work with the Ai Studio API

*Read this in other languages: [English](Manual_AiStudio.md), [Português](Manual_AiStudio.pr.md), [Español](Manual_AiStudio.es.md)*

![banner](imgs/Banner_AiStudio.png)
## How to install this module

To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.


## Description of the commands

### Login

Login to Ai Studio
|Parameters|Description|example|
| --- | --- | --- |
|API Key|API Key generated in Ai Studio.|eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ey...|
|Server|Ai Studio server to use.|PROD|
|Assign result to variable|Variable where the result will be stored.|Variable|

### Get tasks

Obtains the tasks of the user
|Parameters|Description|example|
| --- | --- | --- |
|Assign result to variable|Variable where the result will be stored.|Variable|

### Run task

Runs a task of the user
|Parameters|Description|example|
| --- | --- | --- |
|Task ID|ID of the task to run.|d0877abb7789b897e0b0|
|Execution mode|Execution mode of the task. Wait for response waits for the task to finish and returns the result. Run in background runs the task in the background and does not wait for it to finish.|WAIT|
|Start date (EMAIL task)|Start date from which the emails will be searched. Mandatory in case the task is of type EMAIL.|30/10/2021|
|End date (EMAIL task)|End date until which the emails will be searched. Mandatory in case the task is of type EMAIL.|30/10/2021|
|Text (text type tasks)|Text to be sent for AiStudio processing.|Lorem ipsum dolor sit amet consectetur adipiscing elit lacinia varius, facilisi venenatis ornare mattis eget nisl curae integer montes molestie, lectus felis ultricies tempor neque mauris nam aptent.|
|Input file|File that will be sent to the task. Required in case the task needs it.|File|
|Connection timeout (sec)|Maximum seconds to establish the connection with AiStudio. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the task response. Default 300 (5 min). If exceeded, the command raises an error.|300|
|Assign result to variable|Variable where the result will be stored.|Variable|
|Return detailed JSON|If checked, instead of the result/False the variable is assigned a JSON with the format {status, status_code, message, reason}.||

#### Migration: enabling "Return detailed JSON"

If the checkbox stays unchecked, nothing changes. Once checked, the variable is **never `False`**: it always holds a JSON `{status, status_code, message, reason}`. Before checking it:

1. **Find where the result variable is used** (conditions, other commands, logs, emails, files).
2. **Update conditions that compare with `False`/`True`**: `{result} == False` becomes `{result}['status'] == False`. Otherwise the condition is never met.
3. **Update where you read the task data**: it is now inside `message`. `{result}['data']` becomes `{result}['message']['data']`.
4. **Error handling stays the same**: if the task fails, the command still raises the error (Try/Catch). In the Catch you can read the cause in `{result}['reason']` and the HTTP code in `{result}['status_code']`.
5. **Check where you display or store the whole variable** (logs, emails, Excel, database): its content has a different shape.
6. **Test the robot twice**: with a task that works and forcing an error (for example, an invalid Task ID).

To roll back, uncheck the checkbox: the command works as before.

### Get results

Get the results of a task by ID
|Parameters|Description|example|
| --- | --- | --- |
|Task ID|ID of the task to get results.|d0877abb7789b897e0b0|
|Assign result to variable|Variable where the result will be stored.|Variable|
