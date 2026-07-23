from project import Application
from project import Tracker


def test_application():
    assert str(Application("Google","Intern",
                       "Interview","2026-07-21",
                       "lop","https://lop.com",
                       "lop")) == ("Company :Google, " 
                                       "Position : Intern, "
                                       f"Status : Interview, "
                                       f"Deadline : 2026-07-21, "
                                       f"location : lop, "
                                       f"job_link : https://lop.com, "
                                       f"notes : lop ")
    dic = {"Company" :"Google", "Position" : "Intern",
                            "Status" : "Interview",
                            "Deadline" : "2026-07-21",
                            "location" : "lop",
                            "job_link" : "https://lop.com",
                            "notes" : "lop"}
    assert Application("Google", "Intern",
                           "Interview", "2026-07-21",
                           "lop", "https://lop.com",
                           "lop").Dictionary()== dic
def test_tract():
    assert str(Tracker()) == '[]'

def test_add_application():
    track = Tracker()
    assert len(track.applications)==0
    track.add_application("m")
    assert len(track.applications)==1
    track.add_application("n")
    assert len(track.applications)==2

def test_view_application():
    track = Tracker()
    assert track.view_application() == "No applications started"
    track.add_application("k")
    assert track.view_application() == "k"
    track.add_application("p")
    assert track.view_application() == "k","p"

def test_search_application(monkeypatch):
    track = Tracker()
    assert track.search_application() == "No applications started"
    k = Application("Google","Intern","Offer","2026-07-23","lop","https://lop.com","lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    se = iter(["1","Google"])
    monkeypatch.setattr("builtins.input",lambda _:next(se))
    assert str(track.search_application()) == str(k)

def test_update_application(monkeypatch):
    track = Tracker()
    assert track.update_application() == "No applications started"
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    se = iter(["Google","1","Salesforce"])
    monkeypatch.setattr("builtins.input", lambda _: next(se))
    assert track.update_application() == [k,l]

def test_delete_application(monkeypatch):
    track = Tracker()
    assert track.delete_application() == "No applications started"
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    se = iter(["Google"])
    monkeypatch.setattr("builtins.input", lambda _: next(se))
    assert track.delete_application() == [l]

def test_save_applications():
    track = Tracker()
    assert track.delete_application() == "No applications started"
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    assert track.save_application() == "Applications saved"

def test_saved_applications():
    track = Tracker()
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    track.save_application()
    assert track.saved_applications() == track.applications

def test_sort_applications(monkeypatch):
    track = Tracker()
    assert track.sort_application() == "No applications to sort"
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    se = iter(["1"])
    monkeypatch.setattr("builtins.input", lambda _: next(se))
    assert str(track.sort_application()) == "['Google->2026-07-23', 'Amazon->2026-07-23']"

def test_filter_application(monkeypatch):
    track = Tracker()
    assert track.filter_application() == "No applications to filter"
    k = Application("Google", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    l = Application("Amazon", "Intern", "Offer", "2026-07-23", "lop", "https://lop.com", "lop")
    track.add_application(k)
    track.add_application(l)
    se = iter(["1","Offer"])
    monkeypatch.setattr("builtins.input", lambda _: next(se))
    assert str(track.filter_application()) == "['Google, Offer', 'Amazon, Offer']"







