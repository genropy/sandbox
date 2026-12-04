#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""Table handler of the LTX local-mode bench.

Both LTX fields of a record are shown with their own satellite columns,
so that a run of *Get document text* tells at a glance whether it dealt
with one field of the record or with both.
"""

from gnr.web.gnrbaseclasses import BaseComponent


class View(BaseComponent):
    """Grid of the bench records, with the satellite columns of both fields."""

    def th_struct(self, struct):
        """Build the grid: both files and what the extraction wrote for each."""
        r = struct.view().rows()
        r.fieldcell('titolo', width='12em')
        r.fieldcell('relazione', width='18em')
        relazione_ltx = r.columnset('relazione_extraction', name='!![it]Relazione info')
        relazione_ltx.fieldcell('relazione_text', width='20em')
        relazione_ltx.fieldcell('relazione_language', width='8em')
        relazione_ltx.fieldcell('relazione_extraction_ts', width='12em')
        relazione_ltx.fieldcell('relazione_extract_error', width='16em')
        r.fieldcell('allegato', width='18em')
        allegato_ltx = r.columnset('allegato_extraction', name='!![it]Allegato info')
        allegato_ltx.fieldcell('allegato_text', width='20em')
        allegato_ltx.fieldcell('allegato_language', width='8em')
        allegato_ltx.fieldcell('allegato_extraction_ts', width='12em')
        allegato_ltx.fieldcell('allegato_extract_error', width='16em')

    def th_order(self):
        """Order the grid by title."""
        return 'titolo'

    def th_query(self):
        """Open the grid on a title search."""
        return dict(column='titolo', op='contains', val='')


class Form(BaseComponent):
    """Form of a bench record: the two uploaders and their extracted text."""

    def th_form(self, form):
        """Build the form: title, both files, the extracted text of each."""
        pane = form.record
        fb = pane.formbuilder(cols=1, border_spacing='4px', width='100%')
        fb.field('titolo', width='30em')
        fb.field('relazione', width='30em')
        fb.field('relazione_text', tag='simpleTextArea', height='6em', width='100%',
                 readOnly=True)
        fb.field('relazione_language', readOnly=True)
        fb.field('relazione_extraction_ts', readOnly=True)
        fb.field('allegato', width='30em')
        fb.field('allegato_text', tag='simpleTextArea', height='6em', width='100%',
                 readOnly=True)
        fb.field('allegato_language', readOnly=True)
        fb.field('allegato_extraction_ts', readOnly=True)

    def th_options(self):
        """Size the record dialog."""
        return dict(dialog_height='600px', dialog_width='760px')
