import datetime

import datetime

def get_current_time():
    _now_ = datetime.datetime.now()
    
   
    _return_date = _now_.strftime("%Y-%m-%d %H:%M:%S")
    
   
    _future_ = _now_ + datetime.timedelta(days=14)
    _deadline_date = _future_.strftime("%Y-%m-%d %H:%M:%S")
    
    return _return_date, _deadline_date