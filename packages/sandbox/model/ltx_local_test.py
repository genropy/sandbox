#!/usr/bin/env python
# encoding: utf-8

"""Bench table for the LTX extension in local mode.

Two columns in local mode on the same record, ``relazione`` and
``allegato``, each with its own satellite columns on this table.  Two
of them are the point: the query of the records still to extract reads
``{field}_extraction_ts``, and a record with a single LTX field cannot
show whether that query drops the record as soon as one of its fields
has been extracted.
"""


class Table(object):
    """``sandbox.ltx_local_test`` table — bench for the LTX local mode."""

    def config_db(self, pkg):
        """Define the bench table: two local-mode columns."""
        tbl = pkg.table('ltx_local_test', pkey='id', name_long='!![it]Prova LTX locale',
                        name_plural='!![it]Prove LTX locale', caption_field='titolo')
        self.sysFields(tbl)
        tbl.column('titolo', name_long='!![it]Titolo', validate_notnull=True)
        tbl.column('relazione', name_long='!![it]Relazione',
                   dest_stn='site:ltx_test/local/{id}/relazione',
                   extensions='pdf,txt,docx,odt',
                   ext_ltx=True)
        tbl.column('allegato', name_long='!![it]Allegato',
                   dest_stn='site:ltx_test/local/{id}/allegato',
                   extensions='pdf,txt,docx,odt',
                   ext_ltx=True)
