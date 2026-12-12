from project.table.table import Table


class InsideTable(Table):
    TABLE_NUMBER_RANGE = range(1, 51)

    @property
    def table_range(self):
        return self.TABLE_NUMBER_RANGE

    @property
    def table_number(self):
        return self.__table_number

    @table_number.setter
    def table_number(self, value):
        if value not in self.TABLE_NUMBER_RANGE:
            raise ValueError("Inside table's number must be between 1 and 50 inclusive!")
        self.__table_number = value
