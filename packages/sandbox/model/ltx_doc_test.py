#!/usr/bin/env python
# encoding: utf-8

"""Bench table for the LTX extension in document mode.

Two columns in document mode on the same record, ``contratto`` and
``fattura``: one column is not enough to show that the query of the
records still to process joins the per-field conditions, so a record
drops out as soon as one of its fields has been dealt with.

``fattura`` declares its language in ``ltx_documentRegister``: a
declared language has to survive the extraction instead of being
replaced by the detected one.

``note`` is a third LTX column, this time in local mode: a table that
carries both modes receives only ``LTXRelatedTableMixin``, because
``mixinLTXMethods`` chooses between the two mixins with an ``elif``.
"""


class Table(object):
    """``sandbox.ltx_doc_test`` table — bench for the LTX document mode."""

    def config_db(self, pkg):
        """Define the bench table: two document-mode columns and a local one."""
        tbl = pkg.table('ltx_doc_test', pkey='id', name_long='!![it]Prova LTX documento',
                        name_plural='!![it]Prove LTX documento', caption_field='titolo')
        self.sysFields(tbl)
        tbl.column('titolo', name_long='!![it]Titolo', validate_notnull=True)
        tbl.column('contratto', name_long='!![it]Contratto',
                   dest_stn='site:ltx_test/doc/{id}/contratto',
                   extensions='pdf,txt,docx,odt',
                   ext_ltx='document',
                   ltx_documentRegister=dict(name='{titolo} - contratto'))
        tbl.column('fattura', name_long='!![it]Fattura',
                   dest_stn='site:ltx_test/doc/{id}/fattura',
                   extensions='pdf,txt,docx,odt',
                   ext_ltx='document',
                   ltx_documentRegister=dict(name='{titolo} - fattura',
                                             language='italian'))
        tbl.column('note', name_long='!![it]Note',
                   dest_stn='site:ltx_test/doc/{id}/note',
                   extensions='pdf,txt,docx,odt',
                   ext_ltx=True)
