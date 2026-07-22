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




