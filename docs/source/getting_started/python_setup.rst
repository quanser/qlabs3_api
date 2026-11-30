.. _Python Setup:

************
Python Setup
************


Prerequisites
-------------

Download Python
^^^^^^^^^^^^^^^

If you don't already have python installed on your computer, you can download
it from `here <https://Python.org/downloads/>`__.

.. important::
    We have currently tested compatibility Python 3.13 or newer.  
    It is advised to not use an earlier version.

.. important::
    Ensure that you check the box that says 'Add Python to Path' when
    installing Python.

Python Package Update
^^^^^^^^^^^^^^^^^^^^^

Python API's are installed with the Quanser SDK and QUARC, but they need to be
added to your python install:

.. tabs::
    .. code-tab:: console Windows

        # Type this into your Windows Command Prompt
        python -m pip install --upgrade pip
        python -m pip install --upgrade --find-links "%QSDK_DIR%python" "%QSDK_DIR%python\quanser_api-2024.3.8-py2.py3-none-any.whl"

    .. code-tab:: console Linux

        wget --no-cache https://repo.quanser.com/debian/release/config/configure_repo.sh
        chmod u+x configure_repo.sh
        ./configure_repo.sh
        rm -f ./configure_repo.sh
        sudo apt update
        sudo apt install qlabs-unreal quanser-sdk
    
    .. code-tab:: console macOS

        # Type this into your macOS Terminal
        python3 -m pip install --upgrade pip
        python3 -m pip install --upgrade --find-links /opt/quanser/python /opt/quanser/python/quanser_api-2024.3.8-py2.py3-none-any.whl

If you have trouble or for more information about our python APIs or 
installing individual python APIs check out the documentation here:
`click here <https://docs.quanser.com/quarc/documentation/python/getting_started.html>`__.

.. TODO: Define environment variables
.. TODO: Add QUARC-specific instructions
