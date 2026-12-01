.. _FAQ:

***
FAQ
***

Can I set the download location for my content?
===============================================

No.

| **Windows:** Content files downloaded to ``%localappdata%\QLabs3``.
| **MacOS:** Content files downloaded to 
| **Ubuntu:**  Content files downloaded to 


I don't see expected content.
=============================

Confirm that you have the necessary licence keys to unlock the content.


Why does QLabs say I don't have any license keys?
=================================================

The first time you open QLabs 3, only a small number of scenarios are
available until you add a license key. Click the key icon in the upper right
to open the license manager, click **Add License**, enter the key provided by
your course coordinator, and click **Apply**. See :ref:`QLabs_Setup` for
screenshots of each step.


Where do I get a license key?
=============================

License keys are provided by your course coordinator.


Why does a module show a Download button instead of opening?
============================================================

The scenario relies on one or more additional asset packs that have not been
downloaded yet. Click **Download** to get them. Asset packs can be shared
between scenarios, so several scenarios may show a download progress bar at the
same time.


How do I open a scenario I downloaded from GitHub or another source?
====================================================================

Use the **File** menu and select **Open**, then navigate to the scenario file.


Which version of Python do I need?
==================================

Python 3.13 or newer. When installing Python, check the box that says
**Add Python to Path**. See :ref:`Python Setup` for the full setup.


Do I need QUARC, or is the Quanser SDK enough?
==============================================

If you are using Python or C/C++ then the Quanser SDK is all you need.  
If you are also using MATLAB Simulink with physical hardware, then you need QUARC.  If you already have
a recent enough version of QUARC installed, that includes all the content from the Quanser SDK, so the Quanser SDK should not also 
be installed.


Should I use the QLabs API or an RT model?
==========================================

This will depend on your content.  If you are using curriculum content, it
will provide guidance on how to use the content with QLabs.  

If you want to create or manipulate actors directly in QLabs without the use
of a real-time digital twin, then you can soley use the QLabs API.

See :ref:`Design Philosophy` for a diagram of both methods.


Why can't I see some features or menus?
=======================================

To keep the interface simple for most users, advanced features are hidden by
default. They can be enabled through the gear options menu in the upper right
of the main screen.

.. TODO: Add the menu path for enabling advanced features.