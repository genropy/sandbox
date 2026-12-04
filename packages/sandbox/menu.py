# encoding: utf-8
class Menu(object):
    def config(self,root,**kwargs):
        root.packageBranch(u"Fatturazione", tags="", pkg="fatt")
        root.packageBranch(u"Test", tags="", pkg="test")
        ltx_test = root.branch(u"Prove LTX", tags="")
        ltx_test.thpage(u"!![it]Prova LTX documento", table='sandbox.ltx_doc_test')
        ltx_test.thpage(u"!![it]Prova LTX locale", table='sandbox.ltx_local_test')
        root.packageBranch(u"LTX", tags="", pkg="ltx")
        root.packageBranch(u"Geo Italia", tags="admin", pkg="glbl")
        root.packageBranch(u"Amministrazione", tags="admin", pkg="adm")
        root.packageBranch(u"Sistema", tags="sysadmin,_DEV_", pkg="sys")
