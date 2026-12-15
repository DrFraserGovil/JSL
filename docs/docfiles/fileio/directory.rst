.. _directory:

Directory Structure
========================

The ``std::filesystem`` library introduced in C++17 has made dealing with files and directories immeasurably easier, but it is couched in terms of iterators, which can sometimes be difficult and unintuitive to work with. The following structure is designed to provide a more object-oriented interface. 

Design Decisions
-------------------------

The following are some non-obvious design decisions it is useful to remember whilst using a ``JSL::IO::Directory``

Static Snapshot
+++++++++++++++++

Each ``IO::Directory`` instance represents a snapshot of the filesystem, taken at the moment of the object's initialisation. There is no live-updating, and so entities recorded within the Directory are not guaranteed to exist at a later point in time. 

The ``Rescan()`` method updates the snapshot (at the cost of invalidating all pointers and references to previous contents).

Unreadable Objects
+++++++++++++++++++

Anything the scan finds but cannot inspect (usually for lack of permissions) is recorded in ``Unreadable``, listed by ``ListUnreadable()``, rather than being dropped. A directory without its read permission cannot be listed, so it records its own path; inside a directory without its execute permission, nothing's type, size or modification time can be read, so each of its contents is recorded instead (including any subdirectories, which are then not scanned). Without this, a locked directory would be indistinguishable from an empty one.

Unreadable objects never appear in ``Files`` or ``Others``. A readable directory still appears in ``Directories`` even if its own contents could not be listed.

Globs & Regular Expressions
++++++++++++++++++++++++++++

When specifying patterns to exclude (during scanning) or include (during matching), there are two different interfaces, distinguished by the function signatures. 

Regular Expressions
/////////////////////

The 'native' method is for the user to construct a regular expression using the ``std::regex`` syntax, and to pass this in as an argument to a function accepting an ``std::regex`` signature. This is the most powerful and expressive means of filtering. 

Globs
/////////

Those familiar with unix-like file systems may find it significantly easier to construct filters based on a globbing-syntax; we provide support for this via the :ref:`glob` interface. This converts a glob-string into an equivalent regular expression. 

These functions are generally templates, accepting any string-like object (``std::string, std::string_view`` and ``const char *``).

The Directory Class
------------------------

.. jsl-class:: JSL::IO::Directory
	:file: IO/Directory.h
