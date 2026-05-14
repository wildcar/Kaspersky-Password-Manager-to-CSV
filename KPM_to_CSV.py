from argparse import ArgumentParser


def csv_escape(value, delimiter):
    """RFC 4180 CSV field escaping: wrap in double quotes if the value contains
    the delimiter, a double quote, or a newline; double any internal quotes."""
    if value is None:
        return ''
    if any(ch in value for ch in (delimiter, '"', '\n', '\r')):
        return '"' + value.replace('"', '""') + '"'
    return value


def join_row(fields, delimiter):
    return delimiter.join(csv_escape(f, delimiter) for f in fields)


class Websites:
    def __init__(self, name, url, login_name, login, password, comment):
        self.website = name
        self.url = url
        self.login_name = login_name
        self.login = login
        self.password = password
        self.comment = comment

    def prepare_print(self, delimiter, nordpass=False):
        if nordpass:
            fields = [self.website, self.url, self.login, self.password, self.comment]
        else:
            fields = [self.website, self.url, self.login_name, self.login, self.password, self.comment]
        return join_row(fields, delimiter)

class Applications:
    def __init__(self, app, login_name, login, password, comment):
        self.app = app
        self.login_name = login_name
        self.login = login
        self.password = password
        self.comment = comment

    def prepare_print(self, delimiter, nordpass=False):
        if nordpass:
            fields = [self.app, '', self.login, self.password, self.comment]
        else:
            fields = [self.app, '', self.login_name, self.login, self.password, self.comment]
        return join_row(fields, delimiter)

class Note:
    def __init__(self, name, text):
        self.name = name
        self.text = text

    def prepare_print(self, delimiter, nordpass=False):
        if nordpass:
            fields = [self.name, '', '', '', self.text]
        else:
            fields = [self.name, '', '', '', '', self.text]
        return join_row(fields, delimiter)


def read_multiline(fd, first_line, prefix_len):
    """Read a (possibly multiline) value starting from first_line.
    Continues consuming lines until the '---' separator or EOF.
    Returns the joined value with real newlines between original lines
    (RFC 4180 multi-line CSV field); trailing blank lines are stripped."""
    lines = [first_line[prefix_len:-1] if first_line.endswith('\n') else first_line[prefix_len:]]
    nxt = fd.readline()
    while nxt and nxt != '---\n':
        lines.append(nxt[:-1] if nxt.endswith('\n') else nxt)
        nxt = fd.readline()
    while lines and lines[-1] == '':
        lines.pop()
    return '\n'.join(lines)


def main():

    argsParser = ArgumentParser(description='Kaspersky Password Manager conveter to CSV')
    argsParser.add_argument('-i', '--input_file', help='Kaspersky Password Manager export file')
    argsParser.add_argument('-o', '--output_file', default='converted_passwords.csv', type=str, help='Custom CSV file name')
    argsParser.add_argument('-n', '--nordpass', default=False, action='store_true', help='Convert to NordPass CSV')
    argsParser.add_argument('-H', '--with-headers', default=False, action='store_true', help='Write a header row as the first line of the CSV')

    args = argsParser.parse_args()

    file = args.input_file
    documento = args.output_file
    nordpass = args.nordpass
    with_headers = args.with_headers

    if file == None:
        argsParser.print_help()
        exit(1)
    
    delimiter = ';'
    websiteslist = []
    applicationslist = []
    noteslist = []
    fd = open(file, 'r', encoding='utf-8')
    buf = fd.readline()

    #Start by reading Websites attributes until Applications section
    while buf !="Applications\n" :
        args = []
        
        ''' Header '''
        buf = fd.readline()
        if buf[:12] == "Website name":
            args.append(buf[14:-1])

            '''Website URL'''
            buf = fd.readline()
            args.append(buf[13:-1])

            '''Login name'''
            buf = fd.readline()
            args.append(buf[12:-1])

            '''Login'''
            buf = fd.readline()
            args.append(buf[7:-1])

            '''Password'''
            buf = fd.readline()
            args.append(buf[10:-1])

            '''Comment'''
            buf = fd.readline()
            args.append(read_multiline(fd, buf, 9))

            websiteslist.append(Websites(*args))

    while buf!="Notes\n" :
        args = []
        
        ''' Header '''
        buf = fd.readline()
        if buf[:11] == "Application" :
            args.append(buf[13:-1])

            '''Login name'''
            buf = fd.readline()
            args.append(buf[12:-1])

            '''Login'''
            buf = fd.readline()
            args.append(buf[7:-1])

            '''Password'''
            buf = fd.readline()
            args.append(buf[10:-1])

            '''Comment'''
            buf = fd.readline()
            args.append(read_multiline(fd, buf, 9))

            applicationslist.append(Applications(*args))
        
    while buf :
        args = []

        buf = fd.readline()
        if buf[:4] == "Name" :
            args.append(buf[6:-1])

            '''Text'''
            buf = fd.readline()
            args.append(read_multiline(fd, buf, 6))

            noteslist.append(Note(*args))

    ''' csv '''
    '''Grupo'''

    fd = open(documento, 'w', encoding='utf-8')

    if with_headers:
        if nordpass:
            fd.write("name;url;username;password;note;cardholdername;cardnumber;cvc;expirydate;zipcode;folder;full_name;phone_number;email;address1;address2;city;country;state\n")
        else:
            fd.write("Website name;Website URL;Login name;Login;Password;Comment\n")
    for aux in websiteslist:
        fd.write((aux.prepare_print(delimiter, nordpass)+'\n'))

    for aux in applicationslist:
        fd.write((aux.prepare_print(delimiter, nordpass)+'\n'))

    for aux in noteslist:
        fd.write((aux.prepare_print(delimiter, nordpass)+'\n'))

    print("Conversion finished - %d converted accounts" % (len(websiteslist)+len(applicationslist)+len(noteslist)))


if __name__ == '__main__':
    main()
