.. Quanser Academic Applications Team - QLabs Documentation, created by
   sphinx-quickstart on Tue May 31 16:06:23 2022.

.. image:: pictures/qlabs_logo_animated.svg
   :alt: Quanser Interactive Labs
   :width: 50%
   :class: q-banner

Quanser Interactive Labs 3 Documentation
==========================================

**Welcome to the QLabs 3 documentation**

This site contains documentation for the virtual environments inside of Quanser
Interactive Labs.  It will walk you through installation and setup as well as
documentation for how to customize your environment.

.. attention:: **Looking for Hardware Documentation?**
   If you are looking for courseware or other hardware documentation for using
   the physical studio (hardware) please check out the `website
   <https://www.quanser.com//>`_.

Design Philosophy
=================
QLabs 3 is designed to provide open-world environments where you can experiment
with digital twins of Quanser hardware using the same code for targeting hardware.
There are two ways to interact with QLabs. The first is to use the API described
in this documentation to communicate directly with the actors placed in QLabs.
This is usually done for spawning new actors procedurally, or manipulating non-digital
twin actors. The second method is using a real-time (RT) model. The RT models simulate Quanser
HIL, media, and communications hardware for highspeed control loops so you can use
the same curriculum or research code from Matlab, Simulink, Python, or C/C++. The 
RT model implements the digital twin dynamics and interfaces with QLabs. 
Pre-compiled digital twin models are provided with curriculum content, or you can develop your own RT
model.

.. image:: pictures/qlabs_interfaces.svg
   :alt: Two ways to interface with QLabs 3. Directly with the QLabs API, or
         indirectly using a real-time (RT) to drive the actors.
   :width: 100%

While QLabs provides a lot of flexibility, the goal is to provide the majority
of users with a streamlined, simple interface so by default, most advanced features
will not be shown.  These can be enabled through the menus if desired. The
:ref:`Getting Started` section will guide you through installation.

Contributing
============
We are always striving to improve our documentation.
You can help by submitting pull requests for fixes or issues for suggestions on
our `GitHub repository
<https://github.com/quanser/qlabs3_api>`__.
See our :ref:`Code Style` page for more information about how to contribute and
our coding practices.

-------------------------------------------------------------------------------

Contents
========
.. Sidebar-only link back to this page; hidden so it stays out of the list below.
.. toctree::
    :hidden:

    Home <self>

.. toctree::
    :maxdepth: 2

    getting_started.rst
    user_interface.rst
    actors.rst
    api.rst
    code_style.rst

* :ref:`genindex`


