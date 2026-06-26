from logging.handlers import TimedRotatingFileHandler, RotatingFileHandler
import os
import time


class WalRotatingFileHandler(TimedRotatingFileHandler, RotatingFileHandler):
    def __init__(self, filename, when='h', interval=1,
                 backupCount=99999, encoding=None, delay=False, utc=False, atTime=None, maxBytes=100 * 1024 * 1024):
        TimedRotatingFileHandler.__init__(self, filename, when, interval, backupCount, encoding, delay, utc, atTime)
        self.maxBytes = maxBytes
        self.backupCount = backupCount
        self.should_size_rollover = False
        self.should_time_rollover = False

    def computeRollover(self, currentTime):
        """
        Work out the rollover time based on the specified time.
        """
        result = currentTime + self.interval
        result -= result % self.interval
        return result

    def shouldRollover(self, record):
        if RotatingFileHandler.shouldRollover(self, record):
            self.should_size_rollover = True
            return 1

        if TimedRotatingFileHandler.shouldRollover(self, record):
            self.should_time_rollover = True
            return 1

        return 0

    def doRollover(self):
        if self.stream:
            self.stream.close()
            self.stream = None
        t = self.rolloverAt - self.interval
        timeTuple = time.localtime(t)
        currentTime = int(time.time())
        if self.should_size_rollover:
            if self.backupCount > 0:
                i = 0
                while 1:
                    i += 1
                    sfn = self.rotation_filename("%s.%d" % (self.baseFilename + "." +
                                                            time.strftime(self.suffix, timeTuple), i))
                    if os.path.exists(sfn):
                        pass
                    else:
                        dfn = sfn
                        break
                self.rotate(self.baseFilename, dfn)
            if not self.delay:
                self.stream = self._open()
        else:
            dfn = self.rotation_filename(self.baseFilename + "." +
                                         time.strftime(self.suffix, timeTuple))
            if os.path.exists(dfn):
                os.remove(dfn)
            self.rotate(self.baseFilename, dfn)
            if self.backupCount > 0:
                for s in self.getFilesToDelete():
                    os.remove(s)
            if not self.delay:
                self.stream = self._open()
            newRolloverAt = self.computeRollover(currentTime)
            while newRolloverAt <= currentTime:
                newRolloverAt = newRolloverAt + self.interval
            self.rolloverAt = newRolloverAt

        self.should_size_rollover = False
        self.should_time_rollover = False