#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""Table handler of the LTX document-mode bench.

The view shows, next to each uploaded file, the columns of the
``ltx.document`` row it is connected to: the extracted text, the
language and the extraction timestamp.  They are what tells whether
both fields of a record have been dealt with, and whether the language
``fattura`` declares has survived the extraction.
"""

from gnr.web.gnrbaseclasses import BaseComponent


class View(BaseComponent):
    """Grid of the bench records, with the LTX columns of each document."""

    def th_struct(self, struct):
        """Build the grid: the files, their LTX documents and the local field."""
        r = struct.view().rows()
        r.fieldcell('titolo', width='12em')
        r.fieldcell('contratto', width='18em')
        contratto_ltx = r.columnset('contratto_ltx', name='!![it]Contratto LTX')
        contratto_ltx.fieldcell('@contratto_ltx_document_id.document_text',
                                name='!![it]Testo', width='20em')
        contratto_ltx.fieldcell('@contratto_ltx_document_id.document_language',
                                name='!![it]Lingua', width='8em')
        contratto_ltx.fieldcell('@contratto_ltx_document_id.document_extraction_ts',
                                name='!![it]Estrazione', width='12em')
        r.fieldcell('fattura', width='18em')
        fattura_ltx = r.columnset('fattura_ltx', name='!![it]Fattura LTX')
        fattura_ltx.fieldcell('@fattura_ltx_document_id.document_text',
                              name='!![it]Testo', width='20em')
        fattura_ltx.fieldcell('@fattura_ltx_document_id.document_language',
                              name='!![it]Lingua', width='8em')
        fattura_ltx.fieldcell('@fattura_ltx_document_id.document_extraction_ts',
                              name='!![it]Estrazione', width='12em')
        r.fieldcell('note', width='18em')
        note_ltx = r.columnset('note_extraction', name='!![it]Note info')
        note_ltx.fieldcell('note_text', width='20em')
        note_ltx.fieldcell('note_language', width='8em')
        note_ltx.fieldcell('note_extraction_ts', width='12em')

    def th_order(self):
        """Order the grid by title."""
        return 'titolo'

    def th_query(self):
        """Open the grid on a title search."""
        return dict(column='titolo', op='contains', val='')


class Form(BaseComponent):
    """Form of a bench record: the three uploaders and what LTX made of them."""

    def th_form(self, form):
        """Build the form: title, the three files, the extracted text of each."""
        pane = form.record
        fb = pane.formbuilder(cols=1, border_spacing='4px', width='100%')
        fb.field('titolo', width='30em')
        fb.field('contratto', width='30em')
        fb.field('@contratto_ltx_document_id.document_text', lbl='!![it]Testo contratto',
                 tag='simpleTextArea', height='6em', width='100%', readOnly=True)
        fb.field('@contratto_ltx_document_id.document_language', lbl='!![it]Lingua contratto',
                 readOnly=True)
        fb.field('fattura', width='30em')
        fb.field('@fattura_ltx_document_id.document_text', lbl='!![it]Testo fattura',
                 tag='simpleTextArea', height='6em', width='100%', readOnly=True)
        fb.field('@fattura_ltx_document_id.document_language', lbl='!![it]Lingua fattura',
                 readOnly=True)
        fb.field('note', width='30em')
        fb.field('note_text', tag='simpleTextArea', height='6em', width='100%', readOnly=True)
        fb.field('note_language', readOnly=True)
        fb.field('note_extraction_ts', readOnly=True)

    def th_options(self):
        """Size the record dialog."""
        return dict(dialog_height='600px', dialog_width='760px')
