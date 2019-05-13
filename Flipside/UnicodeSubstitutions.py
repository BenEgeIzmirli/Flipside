# Adapted from Chris Weber's Unicode fuzzer, found at:
# https://github.com/cweb/unicode-hax/

BESTFIT_SUBSTITUTIONS = {
    "0x0021": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x00A8",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0081",
                "Name": "#START OF SIGNIFICANCE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00a1",
                "Name": "Inverted Exclamation Mark"
            },
            {
                "Unicode": "0x01c3",
                "Name": "Latin Letter Retroflex Click"
            },
            {
                "Unicode": "0x203c",
                "Name": "Double Exclamation Mark"
            },
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x203c",
                "Name": "Double Exclamation Mark"
            },
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x01c3",
                "Name": "Latin Letter Retroflex Click"
            },
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x203c",
                "Name": "Double Exclamation Mark"
            },
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x01c3",
                "Name": "Latin Letter Retroflex Click"
            },
            {
                "Unicode": "0x203c",
                "Name": "Double Exclamation Mark"
            },
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff01",
                "Name": "Fullwidth Exclamation Mark"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0081",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0081",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0081",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0081",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2701",
                "Name": "# UPPER BLADE SCISSORS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2701",
                "Name": "# UPPER BLADE SCISSORS"
            }
        ]
    },
    "0x0022": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0029",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0082",
                "Name": "#FIELD SEPARATOR"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x02ba",
                "Name": "Modifier Letter Double Prime"
            },
            {
                "Unicode": "0x030e",
                "Name": "Combining Double Vertical Line Above"
            },
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x02ba",
                "Name": "Modifier Letter Double Prime"
            },
            {
                "Unicode": "0x030e",
                "Name": "Combining Double Vertical Line Above"
            },
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x02ba",
                "Name": "Modifier Letter Double Prime"
            },
            {
                "Unicode": "0x301d",
                "Name": "Reversed Double Prime Quotation Mark"
            },
            {
                "Unicode": "0x301e",
                "Name": "Double Prime Quotation Mark"
            },
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff02",
                "Name": "Fullwidth Quotation Mark"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0082",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0082",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0082",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0082",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2702",
                "Name": "# BLACK SCISSORS"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2200",
                "Name": "# FOR ALL"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2200",
                "Name": "# FOR ALL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2702",
                "Name": "# BLACK SCISSORS"
            }
        ]
    },
    "0x0023": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003C",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0083",
                "Name": "#WORD UNDERSCORE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff03",
                "Name": "Fullwidth Number Sign"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0083",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0083",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0083",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0083",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2703",
                "Name": "# LOWER BLADE SCISSORS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2703",
                "Name": "# LOWER BLADE SCISSORS"
            }
        ]
    },
    "0x0024": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2264",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0084",
                "Name": "#BYPASS OR INHIBIT PRESENTATION"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff04",
                "Name": "Fullwidth Dollar Sign"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0084",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0084",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0084",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0084",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2704",
                "Name": "# WHITE SCISSORS"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2203",
                "Name": "# THERE EXISTS"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2203",
                "Name": "# THERE EXISTS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2704",
                "Name": "# WHITE SCISSORS"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A4",
                "Name": "#"
            }
        ]
    },
    "0x0025": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003D",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x000A",
                "Name": "#LINE FEED"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x066a",
                "Name": "Arabic Percent Sign"
            },
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x066a",
                "Name": "Arabic Percent Sign"
            },
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x066a",
                "Name": "Arabic Percent Sign"
            },
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff05",
                "Name": "Fullwidth Percent Sign"
            }
        ],
        "CP864": [
            {
                "Unicode": "0x066a",
                "Name": "#ARABIC PERCENT SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x000A",
                "Name": "#LINE FEED"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x000A",
                "Name": "#LINE FEED"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x000A",
                "Name": "#LINE FEED"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x000A",
                "Name": "#LINE FEED"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x260E",
                "Name": "# BLACK TELEPHONE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x260E",
                "Name": "# BLACK TELEPHONE"
            }
        ]
    },
    "0x0026": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003E",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0017",
                "Name": "#END OF TRANSMISSION BLOCK"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff06",
                "Name": "Fullwidth Ampersand"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0017",
                "Name": "#END OF TRANSMISSION BLOCK"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0017",
                "Name": "#END OF TRANSMISSION BLOCK"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0017",
                "Name": "#END OF TRANSMISSION BLOCK"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0017",
                "Name": "#END OF TRANSMISSION BLOCK"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2706",
                "Name": "# TELEPHONE LOCATION SIGN"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2706",
                "Name": "# TELEPHONE LOCATION SIGN"
            }
        ]
    },
    "0x0027": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x005D",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x001B",
                "Name": "#ESCAPE"
            }
        ],
        "US-ASCII-QUOTES": [
            {
                "Unicode": "0x2019",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x02b9",
                "Name": "Modifier Letter Prime"
            },
            {
                "Unicode": "0x02bc",
                "Name": "Modifier Letter Apostrophe"
            },
            {
                "Unicode": "0x02c8",
                "Name": "Modifier Letter Vertical Line"
            },
            {
                "Unicode": "0x2032",
                "Name": "Prime"
            },
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x02b9",
                "Name": "Modifier Letter Prime"
            },
            {
                "Unicode": "0x02bc",
                "Name": "Modifier Letter Apostrophe"
            },
            {
                "Unicode": "0x02c8",
                "Name": "Modifier Letter Vertical Line"
            },
            {
                "Unicode": "0x2032",
                "Name": "Prime"
            },
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x02b9",
                "Name": "Modifier Letter Prime"
            },
            {
                "Unicode": "0x02bc",
                "Name": "Modifier Letter Apostrophe"
            },
            {
                "Unicode": "0x02c8",
                "Name": "Modifier Letter Vertical Line"
            },
            {
                "Unicode": "0x02d9",
                "Name": "Dot Above"
            },
            {
                "Unicode": "0x2032",
                "Name": "Prime"
            },
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff07",
                "Name": "Fullwidth Apostrophe"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x001B",
                "Name": "#ESCAPE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x001B",
                "Name": "#ESCAPE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x001B",
                "Name": "#ESCAPE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x001B",
                "Name": "#ESCAPE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2707",
                "Name": "# TAPE DRIVE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x220D",
                "Name": "# SMALL CONTAINS AS MEMBER"
            }
        ],
        "stdenc": [
            {
                "Unicode": "0x2019",
                "Name": "# RIGHT SINGLE QUOTATION MARK"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x220B",
                "Name": "# CONTAINS AS MEMBER"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2707",
                "Name": "# TAPE DRIVE"
            }
        ]
    },
    "0x0028": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2227",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0088",
                "Name": "#SET ATTRIBUTE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2320",
                "Name": "Top Half Integral"
            },
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff08",
                "Name": "Fullwidth Left Parenthesis"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0088",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0088",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0088",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0088",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2708",
                "Name": "# AIRPLANE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2708",
                "Name": "# AIRPLANE"
            }
        ]
    },
    "0x0029": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2228",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0089",
                "Name": "#START FIELD EXTENDED"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2321",
                "Name": "Bottom Half Integral"
            },
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff09",
                "Name": "Fullwidth Right Parenthesis"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0089",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0089",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0089",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0089",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2709",
                "Name": "# ENVELOPE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2709",
                "Name": "# ENVELOPE"
            }
        ]
    },
    "0x002A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2260",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x008A",
                "Name": "#SET MODE OR SWITCH"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008A",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008A",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008A",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008A",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x261B",
                "Name": "# BLACK RIGHT POINTING INDEX"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2217",
                "Name": "# ASTERISK OPERATOR"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2217",
                "Name": "# ASTERISK OPERATOR"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x261B",
                "Name": "# BLACK RIGHT POINTING INDEX"
            }
        ]
    },
    "0x002B": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x00F7",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x008B",
                "Name": "#CONTROL SEQUENCE PREFIX"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008B",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008B",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008B",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008B",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x261E",
                "Name": "# WHITE RIGHT POINTING INDEX"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x261E",
                "Name": "# WHITE RIGHT POINTING INDEX"
            }
        ]
    },
    "0x002D": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x002B",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0005",
                "Name": "#ENQUIRY"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0005",
                "Name": "#ENQUIRY"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0005",
                "Name": "#ENQUIRY"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0005",
                "Name": "#ENQUIRY"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0005",
                "Name": "#ENQUIRY"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x270D",
                "Name": "# WRITING HAND"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2212",
                "Name": "# MINUS SIGN"
            }
        ],
        "stdenc": [
            {
                "Unicode": "0x00AD",
                "Name": "# SOFT HYPHEN"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2212",
                "Name": "# MINUS SIGN"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x270D",
                "Name": "# WRITING HAND"
            }
        ]
    },
    "0x003A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0028",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x009A",
                "Name": "#REVERSE FORM FEED"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x009A",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x009A",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x009A",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x009A",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271A",
                "Name": "# HEAVY GREEK CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271A",
                "Name": "# HEAVY GREEK CROSS"
            }
        ]
    },
    "0x003B": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x005B",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x009B",
                "Name": "#CUSTOMER USE THREE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x009B",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x009B",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x009B",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x009B",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271B",
                "Name": "# OPEN CENTRE CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271B",
                "Name": "# OPEN CENTRE CROSS"
            }
        ]
    },
    "0x003C": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003B",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0014",
                "Name": "#DEVICE CONTROL FOUR"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0014",
                "Name": "#DEVICE CONTROL FOUR"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0014",
                "Name": "#DEVICE CONTROL FOUR"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0014",
                "Name": "#DEVICE CONTROL FOUR"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0014",
                "Name": "#DEVICE CONTROL FOUR"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271C",
                "Name": "# HEAVY OPEN CENTRE CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271C",
                "Name": "# HEAVY OPEN CENTRE CROSS"
            }
        ]
    },
    "0x003D": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x00D7",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0015",
                "Name": "#NEGATIVE ACKNOWLEDGE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0015",
                "Name": "#NEGATIVE ACKNOWLEDGE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0015",
                "Name": "#NEGATIVE ACKNOWLEDGE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0015",
                "Name": "#NEGATIVE ACKNOWLEDGE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0015",
                "Name": "#NEGATIVE ACKNOWLEDGE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271D",
                "Name": "# LATIN CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271D",
                "Name": "# LATIN CROSS"
            }
        ]
    },
    "0x003E": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x009E",
                "Name": "#<reserved>"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x009E",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x009E",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x009E",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x009E",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271E",
                "Name": "# SHADOWED WHITE LATIN CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271E",
                "Name": "# SHADOWED WHITE LATIN CROSS"
            }
        ]
    },
    "0x003F": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x005C",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x001A",
                "Name": "#SUBSTITUTE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x001A",
                "Name": "#SUBSTITUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x001A",
                "Name": "#SUBSTITUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x001A",
                "Name": "#SUBSTITUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x001A",
                "Name": "#SUBSTITUTE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x271F",
                "Name": "# OUTLINED LATIN CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x271F",
                "Name": "# OUTLINED LATIN CROSS"
            }
        ]
    },
    "0x0040": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x00AF",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0020",
                "Name": "#SPACE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff20",
                "Name": "Fullwidth Commercial At"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0020",
                "Name": "#SPACE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0020",
                "Name": "#SPACE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0020",
                "Name": "#SPACE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0020",
                "Name": "#SPACE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2720",
                "Name": "# MALTESE CROSS"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2245",
                "Name": "# APPROXIMATELY EQUAL TO"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2245",
                "Name": "# APPROXIMATELY EQUAL TO"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2720",
                "Name": "# MALTESE CROSS"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A1",
                "Name": "#"
            }
        ]
    },
    "0x0041": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x237A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D0",
                "Name": "#HEBREW LETTER ALEF"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00c0",
                "Name": "Latin Capital Letter A With Grave"
            },
            {
                "Unicode": "0x00c3",
                "Name": "Latin Capital Letter A With Tilde"
            },
            {
                "Unicode": "0x00c5",
                "Name": "Latin Capital Letter A With Ring Above"
            },
            {
                "Unicode": "0x00c6",
                "Name": "Latin Capital Ligature Ae"
            },
            {
                "Unicode": "0x0100",
                "Name": "Latin Capital Letter A With Macron"
            },
            {
                "Unicode": "0x01cd",
                "Name": "Latin Capital Letter A With Caron"
            },
            {
                "Unicode": "0x01de",
                "Name": "Latin Capital Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00c0",
                "Name": "Latin Capital Letter A With Grave"
            },
            {
                "Unicode": "0x00c1",
                "Name": "Latin Capital Letter A With Acute"
            },
            {
                "Unicode": "0x00c2",
                "Name": "Latin Capital Letter A With Circumflex"
            },
            {
                "Unicode": "0x00c3",
                "Name": "Latin Capital Letter A With Tilde"
            },
            {
                "Unicode": "0x00c4",
                "Name": "Latin Capital Letter A With Diaeresis"
            },
            {
                "Unicode": "0x00c5",
                "Name": "Latin Capital Letter A With Ring Above"
            },
            {
                "Unicode": "0x0100",
                "Name": "Latin Capital Letter A With Macron"
            },
            {
                "Unicode": "0x0102",
                "Name": "Latin Capital Letter A With Breve"
            },
            {
                "Unicode": "0x0104",
                "Name": "Latin Capital Letter A With Ogonek"
            },
            {
                "Unicode": "0x01cd",
                "Name": "Latin Capital Letter A With Caron"
            },
            {
                "Unicode": "0x01de",
                "Name": "Latin Capital Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0100",
                "Name": "Latin Capital Letter A With Macron"
            },
            {
                "Unicode": "0x0102",
                "Name": "Latin Capital Letter A With Breve"
            },
            {
                "Unicode": "0x0104",
                "Name": "Latin Capital Letter A With Ogonek"
            },
            {
                "Unicode": "0x01cd",
                "Name": "Latin Capital Letter A With Caron"
            },
            {
                "Unicode": "0x01de",
                "Name": "Latin Capital Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00c0",
                "Name": "Latin Capital Letter A With Grave"
            },
            {
                "Unicode": "0x00c1",
                "Name": "Latin Capital Letter A With Acute"
            },
            {
                "Unicode": "0x00c2",
                "Name": "Latin Capital Letter A With Circumflex"
            },
            {
                "Unicode": "0x00c3",
                "Name": "Latin Capital Letter A With Tilde"
            },
            {
                "Unicode": "0x00c4",
                "Name": "Latin Capital Letter A With Diaeresis"
            },
            {
                "Unicode": "0x00c5",
                "Name": "Latin Capital Letter A With Ring Above"
            },
            {
                "Unicode": "0x0100",
                "Name": "Latin Capital Letter A With Macron"
            },
            {
                "Unicode": "0x0102",
                "Name": "Latin Capital Letter A With Breve"
            },
            {
                "Unicode": "0x0104",
                "Name": "Latin Capital Letter A With Ogonek"
            },
            {
                "Unicode": "0x01cd",
                "Name": "Latin Capital Letter A With Caron"
            },
            {
                "Unicode": "0x01de",
                "Name": "Latin Capital Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0100",
                "Name": "Latin Capital Letter A With Macron"
            },
            {
                "Unicode": "0x0102",
                "Name": "Latin Capital Letter A With Breve"
            },
            {
                "Unicode": "0x0104",
                "Name": "Latin Capital Letter A With Ogonek"
            },
            {
                "Unicode": "0x01cd",
                "Name": "Latin Capital Letter A With Caron"
            },
            {
                "Unicode": "0x01de",
                "Name": "Latin Capital Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00c0",
                "Name": "A Grave -> A(#25995)"
            },
            {
                "Unicode": "0x00c2",
                "Name": "A Circumflex -> A(#25995)"
            },
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff21",
                "Name": "Fullwidth Latin Capital Letter A"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00A0",
                "Name": "#NO-BREAK SPACE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00A0",
                "Name": "#NO-BREAK SPACE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00A0",
                "Name": "#NO-BREAK SPACE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0391",
                "Name": "#GREEK CAPITAL LETTER ALPHA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2721",
                "Name": "# STAR OF DAVID"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0391",
                "Name": "# GREEK CAPITAL LETTER ALPHA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0391",
                "Name": "# GREEK CAPITAL LETTER ALPHA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2721",
                "Name": "# STAR OF DAVID"
            }
        ]
    },
    "0x0042": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22A5",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D1",
                "Name": "#HEBREW LETTER BET"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x212c",
                "Name": "Script Capital B"
            },
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x212c",
                "Name": "Script Capital B"
            },
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x212c",
                "Name": "Script Capital B"
            },
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff22",
                "Name": "Fullwidth Latin Capital Letter B"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E2",
                "Name": "#LATIN SMALL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E2",
                "Name": "#LATIN SMALL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E2",
                "Name": "#LATIN SMALL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0392",
                "Name": "#GREEK CAPITAL LETTER BETA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2722",
                "Name": "# FOUR TEARDROP-SPOKED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0392",
                "Name": "# GREEK CAPITAL LETTER BETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0392",
                "Name": "# GREEK CAPITAL LETTER BETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2722",
                "Name": "# FOUR TEARDROP-SPOKED ASTERISK"
            }
        ]
    },
    "0x0043": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2229",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D2",
                "Name": "#HEBREW LETTER GIMEL"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0108",
                "Name": "Latin Capital Letter C With Circumflex"
            },
            {
                "Unicode": "0x010a",
                "Name": "Latin Capital Letter C With Dot Above"
            },
            {
                "Unicode": "0x2102",
                "Name": "Double-Struck Capital C"
            },
            {
                "Unicode": "0x212d",
                "Name": "Black-Letter Capital C"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00c7",
                "Name": "Latin Capital Letter C With Cedilla"
            },
            {
                "Unicode": "0x0106",
                "Name": "Latin Capital Letter C With Acute"
            },
            {
                "Unicode": "0x0108",
                "Name": "Latin Capital Letter C With Circumflex"
            },
            {
                "Unicode": "0x010a",
                "Name": "Latin Capital Letter C With Dot Above"
            },
            {
                "Unicode": "0x010c",
                "Name": "Latin Capital Letter C With Caron"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0106",
                "Name": "Latin Capital Letter C With Acute"
            },
            {
                "Unicode": "0x0108",
                "Name": "Latin Capital Letter C With Circumflex"
            },
            {
                "Unicode": "0x010a",
                "Name": "Latin Capital Letter C With Dot Above"
            },
            {
                "Unicode": "0x010c",
                "Name": "Latin Capital Letter C With Caron"
            },
            {
                "Unicode": "0x2102",
                "Name": "Double-Struck Capital C"
            },
            {
                "Unicode": "0x212d",
                "Name": "Black-Letter Capital C"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00c7",
                "Name": "Latin Capital Letter C With Cedilla"
            },
            {
                "Unicode": "0x0106",
                "Name": "Latin Capital Letter C With Acute"
            },
            {
                "Unicode": "0x0108",
                "Name": "Latin Capital Letter C With Circumflex"
            },
            {
                "Unicode": "0x010a",
                "Name": "Latin Capital Letter C With Dot Above"
            },
            {
                "Unicode": "0x010c",
                "Name": "Latin Capital Letter C With Caron"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0106",
                "Name": "Latin Capital Letter C With Acute"
            },
            {
                "Unicode": "0x0108",
                "Name": "Latin Capital Letter C With Circumflex"
            },
            {
                "Unicode": "0x010a",
                "Name": "Latin Capital Letter C With Dot Above"
            },
            {
                "Unicode": "0x010c",
                "Name": "Latin Capital Letter C With Caron"
            },
            {
                "Unicode": "0x2102",
                "Name": "Double-Struck Capital C"
            },
            {
                "Unicode": "0x212d",
                "Name": "Black-Letter Capital C"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00c7",
                "Name": "C Cedilla -> C(#25995)"
            },
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff23",
                "Name": "Fullwidth Latin Capital Letter C"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E4",
                "Name": "#LATIN SMALL LETTER A WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E4",
                "Name": "#LATIN SMALL LETTER A WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E4",
                "Name": "#LATIN SMALL LETTER A WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0393",
                "Name": "#GREEK CAPITAL LETTER GAMMA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2723",
                "Name": "# FOUR BALLOON-SPOKED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A7",
                "Name": "# GREEK CAPITAL LETTER CHI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A7",
                "Name": "# GREEK CAPITAL LETTER CHI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2723",
                "Name": "# FOUR BALLOON-SPOKED ASTERISK"
            }
        ]
    },
    "0x0044": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x230A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D3",
                "Name": "#HEBREW LETTER DALET"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x010e",
                "Name": "Latin Capital Letter D With Caron"
            },
            {
                "Unicode": "0x0110",
                "Name": "Latin Capital Letter D With Stroke"
            },
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x010e",
                "Name": "Latin Capital Letter D With Caron"
            },
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x010e",
                "Name": "Latin Capital Letter D With Caron"
            },
            {
                "Unicode": "0x0110",
                "Name": "Latin Capital Letter D With Stroke"
            },
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x010e",
                "Name": "Latin Capital Letter D With Caron"
            },
            {
                "Unicode": "0x0110",
                "Name": "Latin Capital Letter D With Stroke"
            },
            {
                "Unicode": "0x0189",
                "Name": "Latin Capital Letter African D"
            },
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff24",
                "Name": "Fullwidth Latin Capital Letter D"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E0",
                "Name": "#LATIN SMALL LETTER A WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E0",
                "Name": "#LATIN SMALL LETTER A WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E0",
                "Name": "#LATIN SMALL LETTER A WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0394",
                "Name": "#GREEK CAPITAL LETTER DELTA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2724",
                "Name": "# HEAVY FOUR BALLOON-SPOKED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0394",
                "Name": "# GREEK CAPITAL LETTER DELTA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0394",
                "Name": "# GREEK CAPITAL LETTER DELTA"
            },
            {
                "Unicode": "0x2206",
                "Name": "# INCREMENT"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2724",
                "Name": "# HEAVY FOUR BALLOON-SPOKED ASTERISK"
            }
        ]
    },
    "0x0045": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x220A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D4",
                "Name": "#HEBREW LETTER HE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00c8",
                "Name": "Latin Capital Letter E With Grave"
            },
            {
                "Unicode": "0x00ca",
                "Name": "Latin Capital Letter E With Circumflex"
            },
            {
                "Unicode": "0x0112",
                "Name": "Latin Capital Letter E With Macron"
            },
            {
                "Unicode": "0x0114",
                "Name": "Latin Capital Letter E With Breve"
            },
            {
                "Unicode": "0x0116",
                "Name": "Latin Capital Letter E With Dot Above"
            },
            {
                "Unicode": "0x2107",
                "Name": "Euler Constant"
            },
            {
                "Unicode": "0x2130",
                "Name": "Script Capital E"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00c8",
                "Name": "Latin Capital Letter E With Grave"
            },
            {
                "Unicode": "0x00c9",
                "Name": "Latin Capital Letter E With Acute"
            },
            {
                "Unicode": "0x00ca",
                "Name": "Latin Capital Letter E With Circumflex"
            },
            {
                "Unicode": "0x00cb",
                "Name": "Latin Capital Letter E With Diaeresis"
            },
            {
                "Unicode": "0x0112",
                "Name": "Latin Capital Letter E With Macron"
            },
            {
                "Unicode": "0x0114",
                "Name": "Latin Capital Letter E With Breve"
            },
            {
                "Unicode": "0x0116",
                "Name": "Latin Capital Letter E With Dot Above"
            },
            {
                "Unicode": "0x0118",
                "Name": "Latin Capital Letter E With Ogonek"
            },
            {
                "Unicode": "0x011a",
                "Name": "Latin Capital Letter E With Caron"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0112",
                "Name": "Latin Capital Letter E With Macron"
            },
            {
                "Unicode": "0x0114",
                "Name": "Latin Capital Letter E With Breve"
            },
            {
                "Unicode": "0x0116",
                "Name": "Latin Capital Letter E With Dot Above"
            },
            {
                "Unicode": "0x0118",
                "Name": "Latin Capital Letter E With Ogonek"
            },
            {
                "Unicode": "0x011a",
                "Name": "Latin Capital Letter E With Caron"
            },
            {
                "Unicode": "0x2107",
                "Name": "Euler Constant"
            },
            {
                "Unicode": "0x2130",
                "Name": "Script Capital E"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00c8",
                "Name": "Latin Capital Letter E With Grave"
            },
            {
                "Unicode": "0x00c9",
                "Name": "Latin Capital Letter E With Acute"
            },
            {
                "Unicode": "0x00ca",
                "Name": "Latin Capital Letter E With Circumflex"
            },
            {
                "Unicode": "0x00cb",
                "Name": "Latin Capital Letter E With Diaeresis"
            },
            {
                "Unicode": "0x0112",
                "Name": "Latin Capital Letter E With Macron"
            },
            {
                "Unicode": "0x0114",
                "Name": "Latin Capital Letter E With Breve"
            },
            {
                "Unicode": "0x0116",
                "Name": "Latin Capital Letter E With Dot Above"
            },
            {
                "Unicode": "0x0118",
                "Name": "Latin Capital Letter E With Ogonek"
            },
            {
                "Unicode": "0x011a",
                "Name": "Latin Capital Letter E With Caron"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0112",
                "Name": "Latin Capital Letter E With Macron"
            },
            {
                "Unicode": "0x0114",
                "Name": "Latin Capital Letter E With Breve"
            },
            {
                "Unicode": "0x0116",
                "Name": "Latin Capital Letter E With Dot Above"
            },
            {
                "Unicode": "0x0118",
                "Name": "Latin Capital Letter E With Ogonek"
            },
            {
                "Unicode": "0x011a",
                "Name": "Latin Capital Letter E With Caron"
            },
            {
                "Unicode": "0x2107",
                "Name": "Euler Constant"
            },
            {
                "Unicode": "0x2130",
                "Name": "Script Capital E"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00c8",
                "Name": "E Grave -> E(#25995)"
            },
            {
                "Unicode": "0x00c9",
                "Name": "E Acute -> E(#25995)"
            },
            {
                "Unicode": "0x00ca",
                "Name": "E Circumflex -> E(#25995)"
            },
            {
                "Unicode": "0x00cb",
                "Name": "E Diaeresis -> E(#25995)"
            },
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff25",
                "Name": "Fullwidth Latin Capital Letter E"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E1",
                "Name": "#LATIN SMALL LETTER A WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E1",
                "Name": "#LATIN SMALL LETTER A WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E1",
                "Name": "#LATIN SMALL LETTER A WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0395",
                "Name": "#GREEK CAPITAL LETTER EPSILON"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2725",
                "Name": "# FOUR CLUB-SPOKED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0395",
                "Name": "# GREEK CAPITAL LETTER EPSILON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0395",
                "Name": "# GREEK CAPITAL LETTER EPSILON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2725",
                "Name": "# FOUR CLUB-SPOKED ASTERISK"
            }
        ]
    },
    "0x0046": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x005F",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D5",
                "Name": "#HEBREW LETTER VAV"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0191",
                "Name": "Latin Capital Letter F With Hook"
            },
            {
                "Unicode": "0x2131",
                "Name": "Script Capital F"
            },
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x03a6",
                "Name": "Greek Capital Letter Phi"
            },
            {
                "Unicode": "0x2131",
                "Name": "Script Capital F"
            },
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2131",
                "Name": "Script Capital F"
            },
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0x0191",
                "Name": "F Hook -> F(#25995)"
            },
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x0191",
                "Name": "F Hook -> F(#25995)"
            },
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff26",
                "Name": "Fullwidth Latin Capital Letter F"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E3",
                "Name": "#LATIN SMALL LETTER A WITH TILDE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E3",
                "Name": "#LATIN SMALL LETTER A WITH TILDE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E3",
                "Name": "#LATIN SMALL LETTER A WITH TILDE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0396",
                "Name": "#GREEK CAPITAL LETTER ZETA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2726",
                "Name": "# BLACK FOUR POINTED STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A6",
                "Name": "# GREEK CAPITAL LETTER PHI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A6",
                "Name": "# GREEK CAPITAL LETTER PHI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2726",
                "Name": "# BLACK FOUR POINTED STAR"
            }
        ]
    },
    "0x0047": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2207",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D6",
                "Name": "#HEBREW LETTER ZAYIN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x011c",
                "Name": "Latin Capital Letter G With Circumflex"
            },
            {
                "Unicode": "0x011e",
                "Name": "Latin Capital Letter G With Breve"
            },
            {
                "Unicode": "0x0120",
                "Name": "Latin Capital Letter G With Dot Above"
            },
            {
                "Unicode": "0x0122",
                "Name": "Latin Capital Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e4",
                "Name": "Latin Capital Letter G With Stroke"
            },
            {
                "Unicode": "0x01e6",
                "Name": "Latin Capital Letter G With Caron"
            },
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x011c",
                "Name": "Latin Capital Letter G With Circumflex"
            },
            {
                "Unicode": "0x011e",
                "Name": "Latin Capital Letter G With Breve"
            },
            {
                "Unicode": "0x0120",
                "Name": "Latin Capital Letter G With Dot Above"
            },
            {
                "Unicode": "0x0122",
                "Name": "Latin Capital Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e4",
                "Name": "Latin Capital Letter G With Stroke"
            },
            {
                "Unicode": "0x01e6",
                "Name": "Latin Capital Letter G With Caron"
            },
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x011c",
                "Name": "Latin Capital Letter G With Circumflex"
            },
            {
                "Unicode": "0x011e",
                "Name": "Latin Capital Letter G With Breve"
            },
            {
                "Unicode": "0x0120",
                "Name": "Latin Capital Letter G With Dot Above"
            },
            {
                "Unicode": "0x0122",
                "Name": "Latin Capital Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e4",
                "Name": "Latin Capital Letter G With Stroke"
            },
            {
                "Unicode": "0x01e6",
                "Name": "Latin Capital Letter G With Caron"
            },
            {
                "Unicode": "0x0393",
                "Name": "Greek Capital Letter Gamma"
            },
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x011c",
                "Name": "Latin Capital Letter G With Circumflex"
            },
            {
                "Unicode": "0x011e",
                "Name": "Latin Capital Letter G With Breve"
            },
            {
                "Unicode": "0x0120",
                "Name": "Latin Capital Letter G With Dot Above"
            },
            {
                "Unicode": "0x0122",
                "Name": "Latin Capital Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e4",
                "Name": "Latin Capital Letter G With Stroke"
            },
            {
                "Unicode": "0x01e6",
                "Name": "Latin Capital Letter G With Caron"
            },
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x011c",
                "Name": "Latin Capital Letter G With Circumflex"
            },
            {
                "Unicode": "0x0120",
                "Name": "Latin Capital Letter G With Dot Above"
            },
            {
                "Unicode": "0x0122",
                "Name": "Latin Capital Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e4",
                "Name": "Latin Capital Letter G With Stroke"
            },
            {
                "Unicode": "0x01e6",
                "Name": "Latin Capital Letter G With Caron"
            },
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff27",
                "Name": "Fullwidth Latin Capital Letter G"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E5",
                "Name": "#LATIN SMALL LETTER A WITH RING ABOVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E5",
                "Name": "#LATIN SMALL LETTER A WITH RING ABOVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E5",
                "Name": "#LATIN SMALL LETTER A WITH RING ABOVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0397",
                "Name": "#GREEK CAPITAL LETTER ETA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2727",
                "Name": "# WHITE FOUR POINTED STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0393",
                "Name": "# GREEK CAPITAL LETTER GAMMA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0393",
                "Name": "# GREEK CAPITAL LETTER GAMMA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2727",
                "Name": "# WHITE FOUR POINTED STAR"
            }
        ]
    },
    "0x0048": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2206",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D7",
                "Name": "#HEBREW LETTER HET"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0124",
                "Name": "Latin Capital Letter H With Circumflex"
            },
            {
                "Unicode": "0x0126",
                "Name": "Latin Capital Letter H With Stroke"
            },
            {
                "Unicode": "0x210b",
                "Name": "Script Capital H"
            },
            {
                "Unicode": "0x210c",
                "Name": "Black-Letter Capital H"
            },
            {
                "Unicode": "0x210d",
                "Name": "Double-Struck Capital H"
            },
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0124",
                "Name": "Latin Capital Letter H With Circumflex"
            },
            {
                "Unicode": "0x0126",
                "Name": "Latin Capital Letter H With Stroke"
            },
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0124",
                "Name": "Latin Capital Letter H With Circumflex"
            },
            {
                "Unicode": "0x0126",
                "Name": "Latin Capital Letter H With Stroke"
            },
            {
                "Unicode": "0x210b",
                "Name": "Script Capital H"
            },
            {
                "Unicode": "0x210c",
                "Name": "Black-Letter Capital H"
            },
            {
                "Unicode": "0x210d",
                "Name": "Double-Struck Capital H"
            },
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0124",
                "Name": "Latin Capital Letter H With Circumflex"
            },
            {
                "Unicode": "0x0126",
                "Name": "Latin Capital Letter H With Stroke"
            },
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0124",
                "Name": "Latin Capital Letter H With Circumflex"
            },
            {
                "Unicode": "0x0126",
                "Name": "Latin Capital Letter H With Stroke"
            },
            {
                "Unicode": "0x210b",
                "Name": "Script Capital H"
            },
            {
                "Unicode": "0x210c",
                "Name": "Black-Letter Capital H"
            },
            {
                "Unicode": "0x210d",
                "Name": "Double-Struck Capital H"
            },
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff28",
                "Name": "Fullwidth Latin Capital Letter H"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E7",
                "Name": "#LATIN SMALL LETTER C WITH CEDILLA"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x007B",
                "Name": "#LEFT CURLY BRACKET"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E7",
                "Name": "#LATIN SMALL LETTER C WITH CEDILLA"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0398",
                "Name": "#GREEK CAPITAL LETTER THETA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2605",
                "Name": "# BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0397",
                "Name": "# GREEK CAPITAL LETTER ETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0397",
                "Name": "# GREEK CAPITAL LETTER ETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2605",
                "Name": "# BLACK STAR"
            }
        ]
    },
    "0x0049": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2373",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D8",
                "Name": "#HEBREW LETTER TET"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00cc",
                "Name": "Latin Capital Letter I With Grave"
            },
            {
                "Unicode": "0x00cf",
                "Name": "Latin Capital Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0128",
                "Name": "Latin Capital Letter I With Tilde"
            },
            {
                "Unicode": "0x012a",
                "Name": "Latin Capital Letter I With Macron"
            },
            {
                "Unicode": "0x012c",
                "Name": "Latin Capital Letter I With Breve"
            },
            {
                "Unicode": "0x012e",
                "Name": "Latin Capital Letter I With Ogonek"
            },
            {
                "Unicode": "0x0130",
                "Name": "Latin Capital Letter I With Dot Above"
            },
            {
                "Unicode": "0x0197",
                "Name": "Latin Capital Letter I With Stroke"
            },
            {
                "Unicode": "0x01cf",
                "Name": "Latin Capital Letter I With Caron"
            },
            {
                "Unicode": "0x2110",
                "Name": "Script Capital I"
            },
            {
                "Unicode": "0x2111",
                "Name": "Black-Letter Capital I"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00cc",
                "Name": "Latin Capital Letter I With Grave"
            },
            {
                "Unicode": "0x00cd",
                "Name": "Latin Capital Letter I With Acute"
            },
            {
                "Unicode": "0x00ce",
                "Name": "Latin Capital Letter I With Circumflex"
            },
            {
                "Unicode": "0x00cf",
                "Name": "Latin Capital Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0128",
                "Name": "Latin Capital Letter I With Tilde"
            },
            {
                "Unicode": "0x012a",
                "Name": "Latin Capital Letter I With Macron"
            },
            {
                "Unicode": "0x012c",
                "Name": "Latin Capital Letter I With Breve"
            },
            {
                "Unicode": "0x012e",
                "Name": "Latin Capital Letter I With Ogonek"
            },
            {
                "Unicode": "0x0130",
                "Name": "Latin Capital Letter I With Dot Above"
            },
            {
                "Unicode": "0x0197",
                "Name": "Latin Capital Letter I With Stroke"
            },
            {
                "Unicode": "0x01cf",
                "Name": "Latin Capital Letter I With Caron"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0128",
                "Name": "Latin Capital Letter I With Tilde"
            },
            {
                "Unicode": "0x012a",
                "Name": "Latin Capital Letter I With Macron"
            },
            {
                "Unicode": "0x012c",
                "Name": "Latin Capital Letter I With Breve"
            },
            {
                "Unicode": "0x012e",
                "Name": "Latin Capital Letter I With Ogonek"
            },
            {
                "Unicode": "0x0130",
                "Name": "Latin Capital Letter I With Dot Above"
            },
            {
                "Unicode": "0x0197",
                "Name": "Latin Capital Letter I With Stroke"
            },
            {
                "Unicode": "0x01cf",
                "Name": "Latin Capital Letter I With Caron"
            },
            {
                "Unicode": "0x2110",
                "Name": "Script Capital I"
            },
            {
                "Unicode": "0x2111",
                "Name": "Black-Letter Capital I"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00cc",
                "Name": "Latin Capital Letter I With Grave"
            },
            {
                "Unicode": "0x00cd",
                "Name": "Latin Capital Letter I With Acute"
            },
            {
                "Unicode": "0x00ce",
                "Name": "Latin Capital Letter I With Circumflex"
            },
            {
                "Unicode": "0x00cf",
                "Name": "Latin Capital Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0128",
                "Name": "Latin Capital Letter I With Tilde"
            },
            {
                "Unicode": "0x012a",
                "Name": "Latin Capital Letter I With Macron"
            },
            {
                "Unicode": "0x012c",
                "Name": "Latin Capital Letter I With Breve"
            },
            {
                "Unicode": "0x012e",
                "Name": "Latin Capital Letter I With Ogonek"
            },
            {
                "Unicode": "0x0130",
                "Name": "Latin Capital Letter I With Dot Above"
            },
            {
                "Unicode": "0x0197",
                "Name": "Latin Capital Letter I With Stroke"
            },
            {
                "Unicode": "0x01cf",
                "Name": "Latin Capital Letter I With Caron"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0128",
                "Name": "Latin Capital Letter I With Tilde"
            },
            {
                "Unicode": "0x012a",
                "Name": "Latin Capital Letter I With Macron"
            },
            {
                "Unicode": "0x012c",
                "Name": "Latin Capital Letter I With Breve"
            },
            {
                "Unicode": "0x012e",
                "Name": "Latin Capital Letter I With Ogonek"
            },
            {
                "Unicode": "0x0197",
                "Name": "Latin Capital Letter I With Stroke"
            },
            {
                "Unicode": "0x01cf",
                "Name": "Latin Capital Letter I With Caron"
            },
            {
                "Unicode": "0x2110",
                "Name": "Script Capital I"
            },
            {
                "Unicode": "0x2111",
                "Name": "Black-Letter Capital I"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00ce",
                "Name": "I Circumflex -> I(#25995)"
            },
            {
                "Unicode": "0x00cf",
                "Name": "I Diaeresis -> I(#25995)"
            },
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff29",
                "Name": "Fullwidth Latin Capital Letter I"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00F1",
                "Name": "#LATIN SMALL LETTER N WITH TILDE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00F1",
                "Name": "#LATIN SMALL LETTER N WITH TILDE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00F1",
                "Name": "#LATIN SMALL LETTER N WITH TILDE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0399",
                "Name": "#GREEK CAPITAL LETTER IOTA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2729",
                "Name": "# STRESS OUTLINED WHITE STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0399",
                "Name": "# GREEK CAPITAL LETTER IOTA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0399",
                "Name": "# GREEK CAPITAL LETTER IOTA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2729",
                "Name": "# STRESS OUTLINED WHITE STAR"
            }
        ]
    },
    "0x004A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2218",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x00A2",
                "Name": "#CENT SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00A2",
                "Name": "#CENT SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C7",
                "Name": "#LATIN CAPITAL LETTER C WITH CEDILLA"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x005B",
                "Name": "#LEFT SQUARE BRACKET"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x005B",
                "Name": "#LEFT SQUARE BRACKET"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272A",
                "Name": "# CIRCLED WHITE STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03D1",
                "Name": "# GREEK THETA SYMBOL"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03D1",
                "Name": "# GREEK THETA SYMBOL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272A",
                "Name": "# CIRCLED WHITE STAR"
            }
        ]
    },
    "0x004B": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0027",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002E",
                "Name": "#FULL STOP"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002E",
                "Name": "#FULL STOP"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002E",
                "Name": "#FULL STOP"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002E",
                "Name": "#FULL STOP"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002E",
                "Name": "#FULL STOP"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272B",
                "Name": "# OPEN CENTRE BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039A",
                "Name": "# GREEK CAPITAL LETTER KAPPA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039A",
                "Name": "# GREEK CAPITAL LETTER KAPPA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272B",
                "Name": "# OPEN CENTRE BLACK STAR"
            }
        ]
    },
    "0x004C": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2395",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003C",
                "Name": "#LESS-THAN SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003C",
                "Name": "#LESS-THAN SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003C",
                "Name": "#LESS-THAN SIGN"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003C",
                "Name": "#LESS-THAN SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003C",
                "Name": "#LESS-THAN SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272C",
                "Name": "# BLACK CENTRE WHITE STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039B",
                "Name": "# GREEK CAPITAL LETTER LAMDA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039B",
                "Name": "# GREEK CAPITAL LETTER LAMDA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272C",
                "Name": "# BLACK CENTRE WHITE STAR"
            }
        ]
    },
    "0x004D": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2223",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0028",
                "Name": "#LEFT PARENTHESIS"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0028",
                "Name": "#LEFT PARENTHESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0028",
                "Name": "#LEFT PARENTHESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0028",
                "Name": "#LEFT PARENTHESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0028",
                "Name": "#LEFT PARENTHESIS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272D",
                "Name": "# OUTLINED BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039C",
                "Name": "# GREEK CAPITAL LETTER MU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039C",
                "Name": "# GREEK CAPITAL LETTER MU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272D",
                "Name": "# OUTLINED BLACK STAR"
            }
        ]
    },
    "0x004E": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22A4",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002B",
                "Name": "#PLUS SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002B",
                "Name": "#PLUS SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002B",
                "Name": "#PLUS SIGN"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002B",
                "Name": "#PLUS SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002B",
                "Name": "#PLUS SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272E",
                "Name": "# HEAVY OUTLINED BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039D",
                "Name": "# GREEK CAPITAL LETTER NU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039D",
                "Name": "# GREEK CAPITAL LETTER NU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272E",
                "Name": "# HEAVY OUTLINED BLACK STAR"
            }
        ]
    },
    "0x004F": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x25CB",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x007C",
                "Name": "#VERTICAL LINE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x007C",
                "Name": "#VERTICAL LINE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0021",
                "Name": "#EXCLAMATION MARK"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0021",
                "Name": "#EXCLAMATION MARK"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0021",
                "Name": "#EXCLAMATION MARK"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x272F",
                "Name": "# PINWHEEL STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039F",
                "Name": "# GREEK CAPITAL LETTER OMICRON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039F",
                "Name": "# GREEK CAPITAL LETTER OMICRON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x272F",
                "Name": "# PINWHEEL STAR"
            }
        ]
    },
    "0x0050": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22C6",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0026",
                "Name": "#AMPERSAND"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2118",
                "Name": "Script Capital P"
            },
            {
                "Unicode": "0x2119",
                "Name": "Double-Struck Capital P"
            },
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x20a7",
                "Name": "Peseta Sign"
            },
            {
                "Unicode": "0x2118",
                "Name": "Script Capital P"
            },
            {
                "Unicode": "0x2119",
                "Name": "Double-Struck Capital P"
            },
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2118",
                "Name": "Script Capital P"
            },
            {
                "Unicode": "0x2119",
                "Name": "Double-Struck Capital P"
            },
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff30",
                "Name": "Fullwidth Latin Capital Letter P"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0026",
                "Name": "#AMPERSAND"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0026",
                "Name": "#AMPERSAND"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0026",
                "Name": "#AMPERSAND"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0026",
                "Name": "#AMPERSAND"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2730",
                "Name": "# SHADOWED WHITE STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A0",
                "Name": "# GREEK CAPITAL LETTER PI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A0",
                "Name": "# GREEK CAPITAL LETTER PI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2730",
                "Name": "# SHADOWED WHITE STAR"
            }
        ]
    },
    "0x0051": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x003F",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05D9",
                "Name": "#HEBREW LETTER YOD"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x211a",
                "Name": "Double-Struck Capital Q"
            },
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x211a",
                "Name": "Double-Struck Capital Q"
            },
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x211a",
                "Name": "Double-Struck Capital Q"
            },
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff31",
                "Name": "Fullwidth Latin Capital Letter Q"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E9",
                "Name": "#LATIN SMALL LETTER E WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E9",
                "Name": "#LATIN SMALL LETTER E WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E9",
                "Name": "#LATIN SMALL LETTER E WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039A",
                "Name": "#GREEK CAPITAL LETTER KAPPA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2731",
                "Name": "# HEAVY ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0398",
                "Name": "# GREEK CAPITAL LETTER THETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0398",
                "Name": "# GREEK CAPITAL LETTER THETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2731",
                "Name": "# HEAVY ASTERISK"
            }
        ]
    },
    "0x0052": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2374",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DA",
                "Name": "#HEBREW LETTER FINAL KAF"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0156",
                "Name": "Latin Capital Letter R With Cedilla"
            },
            {
                "Unicode": "0x211b",
                "Name": "Script Capital R"
            },
            {
                "Unicode": "0x211c",
                "Name": "Black-Letter Capital R"
            },
            {
                "Unicode": "0x211d",
                "Name": "Double-Struck Capital R"
            },
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0154",
                "Name": "Latin Capital Letter R With Acute"
            },
            {
                "Unicode": "0x0156",
                "Name": "Latin Capital Letter R With Cedilla"
            },
            {
                "Unicode": "0x0158",
                "Name": "Latin Capital Letter R With Caron"
            },
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0154",
                "Name": "Latin Capital Letter R With Acute"
            },
            {
                "Unicode": "0x0156",
                "Name": "Latin Capital Letter R With Cedilla"
            },
            {
                "Unicode": "0x0158",
                "Name": "Latin Capital Letter R With Caron"
            },
            {
                "Unicode": "0x211b",
                "Name": "Script Capital R"
            },
            {
                "Unicode": "0x211c",
                "Name": "Black-Letter Capital R"
            },
            {
                "Unicode": "0x211d",
                "Name": "Double-Struck Capital R"
            },
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0154",
                "Name": "Latin Capital Letter R With Acute"
            },
            {
                "Unicode": "0x0156",
                "Name": "Latin Capital Letter R With Cedilla"
            },
            {
                "Unicode": "0x0158",
                "Name": "Latin Capital Letter R With Caron"
            },
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0154",
                "Name": "Latin Capital Letter R With Acute"
            },
            {
                "Unicode": "0x0156",
                "Name": "Latin Capital Letter R With Cedilla"
            },
            {
                "Unicode": "0x0158",
                "Name": "Latin Capital Letter R With Caron"
            },
            {
                "Unicode": "0x211b",
                "Name": "Script Capital R"
            },
            {
                "Unicode": "0x211c",
                "Name": "Black-Letter Capital R"
            },
            {
                "Unicode": "0x211d",
                "Name": "Double-Struck Capital R"
            },
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff32",
                "Name": "Fullwidth Latin Capital Letter R"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00EA",
                "Name": "#LATIN SMALL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00EA",
                "Name": "#LATIN SMALL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00EA",
                "Name": "#LATIN SMALL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039B",
                "Name": "#GREEK CAPITAL LETTER LAMDA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2732",
                "Name": "# OPEN CENTRE ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A1",
                "Name": "# GREEK CAPITAL LETTER RHO"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A1",
                "Name": "# GREEK CAPITAL LETTER RHO"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2732",
                "Name": "# OPEN CENTRE ASTERISK"
            }
        ]
    },
    "0x0053": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2308",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DB",
                "Name": "#HEBREW LETTER KAF"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x015c",
                "Name": "Latin Capital Letter S With Circumflex"
            },
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x015a",
                "Name": "Latin Capital Letter S With Acute"
            },
            {
                "Unicode": "0x015c",
                "Name": "Latin Capital Letter S With Circumflex"
            },
            {
                "Unicode": "0x015e",
                "Name": "Latin Capital Letter S With Cedilla"
            },
            {
                "Unicode": "0x0160",
                "Name": "Latin Capital Letter S With Caron"
            },
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x015a",
                "Name": "Latin Capital Letter S With Acute"
            },
            {
                "Unicode": "0x015c",
                "Name": "Latin Capital Letter S With Circumflex"
            },
            {
                "Unicode": "0x015e",
                "Name": "Latin Capital Letter S With Cedilla"
            },
            {
                "Unicode": "0x03a3",
                "Name": "Greek Capital Letter Sigma"
            },
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x015a",
                "Name": "Latin Capital Letter S With Acute"
            },
            {
                "Unicode": "0x015c",
                "Name": "Latin Capital Letter S With Circumflex"
            },
            {
                "Unicode": "0x015e",
                "Name": "Latin Capital Letter S With Cedilla"
            },
            {
                "Unicode": "0x0160",
                "Name": "Latin Capital Letter S With Caron"
            },
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x015a",
                "Name": "Latin Capital Letter S With Acute"
            },
            {
                "Unicode": "0x015c",
                "Name": "Latin Capital Letter S With Circumflex"
            },
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff33",
                "Name": "Fullwidth Latin Capital Letter S"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00EB",
                "Name": "#LATIN SMALL LETTER E WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00EB",
                "Name": "#LATIN SMALL LETTER E WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00EB",
                "Name": "#LATIN SMALL LETTER E WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039C",
                "Name": "#GREEK CAPITAL LETTER MU"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2733",
                "Name": "# EIGHT SPOKED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A3",
                "Name": "# GREEK CAPITAL LETTER SIGMA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A3",
                "Name": "# GREEK CAPITAL LETTER SIGMA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2733",
                "Name": "# EIGHT SPOKED ASTERISK"
            }
        ]
    },
    "0x0054": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x223C",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DC",
                "Name": "#HEBREW LETTER LAMED"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0166",
                "Name": "Latin Capital Letter T With Stroke"
            },
            {
                "Unicode": "0x01ae",
                "Name": "Latin Capital Letter T With Retroflex Hook"
            },
            {
                "Unicode": "0x252c",
                "Name": "Box Drawings Light Down And Horizontal"
            },
            {
                "Unicode": "0x2566",
                "Name": "Box Drawings Double Down And Horizontal"
            },
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0162",
                "Name": "Latin Capital Letter T With Cedilla"
            },
            {
                "Unicode": "0x0164",
                "Name": "Latin Capital Letter T With Caron"
            },
            {
                "Unicode": "0x0166",
                "Name": "Latin Capital Letter T With Stroke"
            },
            {
                "Unicode": "0x01ae",
                "Name": "Latin Capital Letter T With Retroflex Hook"
            },
            {
                "Unicode": "0x252c",
                "Name": "Box Drawings Light Down And Horizontal"
            },
            {
                "Unicode": "0x2564",
                "Name": "Box Drawings Down Single And Horizontal Double"
            },
            {
                "Unicode": "0x2565",
                "Name": "Box Drawings Down Double And Horizontal Single"
            },
            {
                "Unicode": "0x2566",
                "Name": "Box Drawings Double Down And Horizontal"
            },
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0162",
                "Name": "Latin Capital Letter T With Cedilla"
            },
            {
                "Unicode": "0x0164",
                "Name": "Latin Capital Letter T With Caron"
            },
            {
                "Unicode": "0x0166",
                "Name": "Latin Capital Letter T With Stroke"
            },
            {
                "Unicode": "0x01ae",
                "Name": "Latin Capital Letter T With Retroflex Hook"
            },
            {
                "Unicode": "0x0398",
                "Name": "Greek Capital Letter Theta"
            },
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0162",
                "Name": "Latin Capital Letter T With Cedilla"
            },
            {
                "Unicode": "0x0164",
                "Name": "Latin Capital Letter T With Caron"
            },
            {
                "Unicode": "0x0166",
                "Name": "Latin Capital Letter T With Stroke"
            },
            {
                "Unicode": "0x01ae",
                "Name": "Latin Capital Letter T With Retroflex Hook"
            },
            {
                "Unicode": "0x252c",
                "Name": "Box Drawings Light Down And Horizontal"
            },
            {
                "Unicode": "0x2566",
                "Name": "Box Drawings Double Down And Horizontal"
            },
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0162",
                "Name": "Latin Capital Letter T With Cedilla"
            },
            {
                "Unicode": "0x0164",
                "Name": "Latin Capital Letter T With Caron"
            },
            {
                "Unicode": "0x0166",
                "Name": "Latin Capital Letter T With Stroke"
            },
            {
                "Unicode": "0x01ae",
                "Name": "Latin Capital Letter T With Retroflex Hook"
            },
            {
                "Unicode": "0x252c",
                "Name": "Box Drawings Light Down And Horizontal"
            },
            {
                "Unicode": "0x2566",
                "Name": "Box Drawings Double Down And Horizontal"
            },
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff34",
                "Name": "Fullwidth Latin Capital Letter T"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00E8",
                "Name": "#LATIN SMALL LETTER E WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00E8",
                "Name": "#LATIN SMALL LETTER E WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00E8",
                "Name": "#LATIN SMALL LETTER E WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039D",
                "Name": "#GREEK CAPITAL LETTER NU"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2734",
                "Name": "# EIGHT POINTED BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A4",
                "Name": "# GREEK CAPITAL LETTER TAU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A4",
                "Name": "# GREEK CAPITAL LETTER TAU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2734",
                "Name": "# EIGHT POINTED BLACK STAR"
            }
        ]
    },
    "0x0055": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2193",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DD",
                "Name": "#HEBREW LETTER FINAL MEM"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00d9",
                "Name": "Latin Capital Letter U With Grave"
            },
            {
                "Unicode": "0x00db",
                "Name": "Latin Capital Letter U With Circumflex"
            },
            {
                "Unicode": "0x0168",
                "Name": "Latin Capital Letter U With Tilde"
            },
            {
                "Unicode": "0x016a",
                "Name": "Latin Capital Letter U With Macron"
            },
            {
                "Unicode": "0x016c",
                "Name": "Latin Capital Letter U With Breve"
            },
            {
                "Unicode": "0x0172",
                "Name": "Latin Capital Letter U With Ogonek"
            },
            {
                "Unicode": "0x01af",
                "Name": "Latin Capital Letter U With Horn"
            },
            {
                "Unicode": "0x01d3",
                "Name": "Latin Capital Letter U With Caron"
            },
            {
                "Unicode": "0x01d5",
                "Name": "Latin Capital Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d7",
                "Name": "Latin Capital Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01d9",
                "Name": "Latin Capital Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01db",
                "Name": "Latin Capital Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00d9",
                "Name": "Latin Capital Letter U With Grave"
            },
            {
                "Unicode": "0x00da",
                "Name": "Latin Capital Letter U With Acute"
            },
            {
                "Unicode": "0x00db",
                "Name": "Latin Capital Letter U With Circumflex"
            },
            {
                "Unicode": "0x00dc",
                "Name": "Latin Capital Letter U With Diaeresis"
            },
            {
                "Unicode": "0x0168",
                "Name": "Latin Capital Letter U With Tilde"
            },
            {
                "Unicode": "0x016a",
                "Name": "Latin Capital Letter U With Macron"
            },
            {
                "Unicode": "0x016c",
                "Name": "Latin Capital Letter U With Breve"
            },
            {
                "Unicode": "0x016e",
                "Name": "Latin Capital Letter U With Ring Above"
            },
            {
                "Unicode": "0x0170",
                "Name": "Latin Capital Letter U With Double Acute"
            },
            {
                "Unicode": "0x0172",
                "Name": "Latin Capital Letter U With Ogonek"
            },
            {
                "Unicode": "0x01af",
                "Name": "Latin Capital Letter U With Horn"
            },
            {
                "Unicode": "0x01d3",
                "Name": "Latin Capital Letter U With Caron"
            },
            {
                "Unicode": "0x01d5",
                "Name": "Latin Capital Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d7",
                "Name": "Latin Capital Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01d9",
                "Name": "Latin Capital Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01db",
                "Name": "Latin Capital Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0168",
                "Name": "Latin Capital Letter U With Tilde"
            },
            {
                "Unicode": "0x016a",
                "Name": "Latin Capital Letter U With Macron"
            },
            {
                "Unicode": "0x016c",
                "Name": "Latin Capital Letter U With Breve"
            },
            {
                "Unicode": "0x016e",
                "Name": "Latin Capital Letter U With Ring Above"
            },
            {
                "Unicode": "0x0170",
                "Name": "Latin Capital Letter U With Double Acute"
            },
            {
                "Unicode": "0x0172",
                "Name": "Latin Capital Letter U With Ogonek"
            },
            {
                "Unicode": "0x01af",
                "Name": "Latin Capital Letter U With Horn"
            },
            {
                "Unicode": "0x01d3",
                "Name": "Latin Capital Letter U With Caron"
            },
            {
                "Unicode": "0x01d5",
                "Name": "Latin Capital Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d7",
                "Name": "Latin Capital Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01d9",
                "Name": "Latin Capital Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01db",
                "Name": "Latin Capital Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00d9",
                "Name": "Latin Capital Letter U With Grave"
            },
            {
                "Unicode": "0x00da",
                "Name": "Latin Capital Letter U With Acute"
            },
            {
                "Unicode": "0x00db",
                "Name": "Latin Capital Letter U With Circumflex"
            },
            {
                "Unicode": "0x00dc",
                "Name": "Latin Capital Letter U With Diaeresis"
            },
            {
                "Unicode": "0x0168",
                "Name": "Latin Capital Letter U With Tilde"
            },
            {
                "Unicode": "0x016a",
                "Name": "Latin Capital Letter U With Macron"
            },
            {
                "Unicode": "0x016c",
                "Name": "Latin Capital Letter U With Breve"
            },
            {
                "Unicode": "0x016e",
                "Name": "Latin Capital Letter U With Ring Above"
            },
            {
                "Unicode": "0x0170",
                "Name": "Latin Capital Letter U With Double Acute"
            },
            {
                "Unicode": "0x0172",
                "Name": "Latin Capital Letter U With Ogonek"
            },
            {
                "Unicode": "0x01af",
                "Name": "Latin Capital Letter U With Horn"
            },
            {
                "Unicode": "0x01d3",
                "Name": "Latin Capital Letter U With Caron"
            },
            {
                "Unicode": "0x01d5",
                "Name": "Latin Capital Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d7",
                "Name": "Latin Capital Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01d9",
                "Name": "Latin Capital Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01db",
                "Name": "Latin Capital Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0168",
                "Name": "Latin Capital Letter U With Tilde"
            },
            {
                "Unicode": "0x016a",
                "Name": "Latin Capital Letter U With Macron"
            },
            {
                "Unicode": "0x016c",
                "Name": "Latin Capital Letter U With Breve"
            },
            {
                "Unicode": "0x016e",
                "Name": "Latin Capital Letter U With Ring Above"
            },
            {
                "Unicode": "0x0170",
                "Name": "Latin Capital Letter U With Double Acute"
            },
            {
                "Unicode": "0x0172",
                "Name": "Latin Capital Letter U With Ogonek"
            },
            {
                "Unicode": "0x01af",
                "Name": "Latin Capital Letter U With Horn"
            },
            {
                "Unicode": "0x01d3",
                "Name": "Latin Capital Letter U With Caron"
            },
            {
                "Unicode": "0x01d5",
                "Name": "Latin Capital Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d7",
                "Name": "Latin Capital Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01d9",
                "Name": "Latin Capital Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01db",
                "Name": "Latin Capital Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00d9",
                "Name": "U Grave -> U(#25995)"
            },
            {
                "Unicode": "0x00db",
                "Name": "U Circumflex -> U(#25995)"
            },
            {
                "Unicode": "0x00dc",
                "Name": "U Diaeresis -> U(#25995)"
            },
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff35",
                "Name": "Fullwidth Latin Capital Letter U"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00ED",
                "Name": "#LATIN SMALL LETTER I WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00ED",
                "Name": "#LATIN SMALL LETTER I WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00ED",
                "Name": "#LATIN SMALL LETTER I WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039E",
                "Name": "#GREEK CAPITAL LETTER XI"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2735",
                "Name": "# EIGHT POINTED PINWHEEL STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A5",
                "Name": "# GREEK CAPITAL LETTER UPSILON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A5",
                "Name": "# GREEK CAPITAL LETTER UPSILON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2735",
                "Name": "# EIGHT POINTED PINWHEEL STAR"
            }
        ]
    },
    "0x0056": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x222A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DE",
                "Name": "#HEBREW LETTER MEM"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff36",
                "Name": "Fullwidth Latin Capital Letter V"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00EE",
                "Name": "#LATIN SMALL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00EE",
                "Name": "#LATIN SMALL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00EE",
                "Name": "#LATIN SMALL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x039F",
                "Name": "#GREEK CAPITAL LETTER OMICRON"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2736",
                "Name": "# SIX POINTED BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C2",
                "Name": "# GREEK SMALL LETTER FINAL SIGMA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C2",
                "Name": "# GREEK SMALL LETTER FINAL SIGMA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2736",
                "Name": "# SIX POINTED BLACK STAR"
            }
        ]
    },
    "0x0057": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2375",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05DF",
                "Name": "#HEBREW LETTER FINAL NUN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0174",
                "Name": "Latin Capital Letter W With Circumflex"
            },
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0174",
                "Name": "Latin Capital Letter W With Circumflex"
            },
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0174",
                "Name": "Latin Capital Letter W With Circumflex"
            },
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0174",
                "Name": "Latin Capital Letter W With Circumflex"
            },
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0174",
                "Name": "Latin Capital Letter W With Circumflex"
            },
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff37",
                "Name": "Fullwidth Latin Capital Letter W"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00EF",
                "Name": "#LATIN SMALL LETTER I WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00EF",
                "Name": "#LATIN SMALL LETTER I WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00EF",
                "Name": "#LATIN SMALL LETTER I WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A0",
                "Name": "#GREEK CAPITAL LETTER PI"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2737",
                "Name": "# EIGHT POINTED RECTILINEAR BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A9",
                "Name": "# GREEK CAPITAL LETTER OMEGA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A9",
                "Name": "# GREEK CAPITAL LETTER OMEGA"
            },
            {
                "Unicode": "0x2126",
                "Name": "# OHM SIGN"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2737",
                "Name": "# EIGHT POINTED RECTILINEAR BLACK STAR"
            }
        ]
    },
    "0x0058": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2283",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E0",
                "Name": "#HEBREW LETTER NUN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff38",
                "Name": "Fullwidth Latin Capital Letter X"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00EC",
                "Name": "#LATIN SMALL LETTER I WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00EC",
                "Name": "#LATIN SMALL LETTER I WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00EC",
                "Name": "#LATIN SMALL LETTER I WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A1",
                "Name": "#GREEK CAPITAL LETTER RHO"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2738",
                "Name": "# HEAVY EIGHT POINTED RECTILINEAR BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x039E",
                "Name": "# GREEK CAPITAL LETTER XI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x039E",
                "Name": "# GREEK CAPITAL LETTER XI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2738",
                "Name": "# HEAVY EIGHT POINTED RECTILINEAR BLACK STAR"
            }
        ]
    },
    "0x0059": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2191",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E1",
                "Name": "#HEBREW LETTER SAMEKH"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00a5",
                "Name": "Yen Sign"
            },
            {
                "Unicode": "0x0176",
                "Name": "Latin Capital Letter Y With Circumflex"
            },
            {
                "Unicode": "0x0178",
                "Name": "Latin Capital Letter Y With Diaeresis"
            },
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00dd",
                "Name": "Latin Capital Letter Y With Acute"
            },
            {
                "Unicode": "0x0176",
                "Name": "Latin Capital Letter Y With Circumflex"
            },
            {
                "Unicode": "0x0178",
                "Name": "Latin Capital Letter Y With Diaeresis"
            },
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0176",
                "Name": "Latin Capital Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00dd",
                "Name": "Latin Capital Letter Y With Acute"
            },
            {
                "Unicode": "0x0176",
                "Name": "Latin Capital Letter Y With Circumflex"
            },
            {
                "Unicode": "0x0178",
                "Name": "Latin Capital Letter Y With Diaeresis"
            },
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x00dd",
                "Name": "Latin Capital Letter Y With Acute"
            },
            {
                "Unicode": "0x0176",
                "Name": "Latin Capital Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff39",
                "Name": "Fullwidth Latin Capital Letter Y"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00DF",
                "Name": "#LATIN SMALL LETTER SHARP S (GERMAN)"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00DF",
                "Name": "#LATIN SMALL LETTER SHARP S (GERMAN)"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00DF",
                "Name": "#LATIN SMALL LETTER SHARP S (GERMAN)"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A3",
                "Name": "#GREEK CAPITAL LETTER SIGMA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2739",
                "Name": "# TWELVE POINTED BLACK STAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03A8",
                "Name": "# GREEK CAPITAL LETTER PSI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03A8",
                "Name": "# GREEK CAPITAL LETTER PSI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2739",
                "Name": "# TWELVE POINTED BLACK STAR"
            }
        ]
    },
    "0x005A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2282",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0021",
                "Name": "#EXCLAMATION MARK"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0021",
                "Name": "#EXCLAMATION MARK"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x011E",
                "Name": "#LATIN CAPITAL LETTER G WITH BREVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x005D",
                "Name": "#RIGHT SQUARE BRACKET"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x005D",
                "Name": "#RIGHT SQUARE BRACKET"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273A",
                "Name": "# SIXTEEN POINTED ASTERISK"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x0396",
                "Name": "# GREEK CAPITAL LETTER ZETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x0396",
                "Name": "# GREEK CAPITAL LETTER ZETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273A",
                "Name": "# SIXTEEN POINTED ASTERISK"
            }
        ]
    },
    "0x005B": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2190",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0024",
                "Name": "#DOLLAR SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0024",
                "Name": "#DOLLAR SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0130",
                "Name": "#LATIN CAPITAL LETTER I WITH DOT ABOVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0024",
                "Name": "#DOLLAR SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0024",
                "Name": "#DOLLAR SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273B",
                "Name": "# TEARDROP-SPOKED ASTERISK"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273B",
                "Name": "# TEARDROP-SPOKED ASTERISK"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00C4",
                "Name": "#"
            }
        ]
    },
    "0x005C": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22A2",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002A",
                "Name": "#ASTERISK"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002A",
                "Name": "#ASTERISK"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002A",
                "Name": "#ASTERISK"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002A",
                "Name": "#ASTERISK"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002A",
                "Name": "#ASTERISK"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273C",
                "Name": "# OPEN CENTRE TEARDROP-SPOKED ASTERISK"
            }
        ],
        "JAPANESE": [
            {
                "Unicode": "0x00A5",
                "Name": "# YEN SIGN"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x2234",
                "Name": "# THEREFORE"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x2234",
                "Name": "# THEREFORE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273C",
                "Name": "# OPEN CENTRE TEARDROP-SPOKED ASTERISK"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00D6",
                "Name": "#"
            }
        ]
    },
    "0x005D": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2192",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0029",
                "Name": "#RIGHT PARENTHESIS"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0029",
                "Name": "#RIGHT PARENTHESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0029",
                "Name": "#RIGHT PARENTHESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0029",
                "Name": "#RIGHT PARENTHESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0029",
                "Name": "#RIGHT PARENTHESIS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273D",
                "Name": "# HEAVY TEARDROP-SPOKED ASTERISK"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273D",
                "Name": "# HEAVY TEARDROP-SPOKED ASTERISK"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00D1",
                "Name": "#"
            }
        ]
    },
    "0x005E": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x2265",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003B",
                "Name": "#SEMICOLON"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003B",
                "Name": "#SEMICOLON"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003B",
                "Name": "#SEMICOLON"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003B",
                "Name": "#SEMICOLON"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003B",
                "Name": "#SEMICOLON"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273E",
                "Name": "# SIX PETALLED BLACK AND WHITE FLORETTE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x22A5",
                "Name": "# UP TACK"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x22A5",
                "Name": "# UP TACK"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273E",
                "Name": "# SIX PETALLED BLACK AND WHITE FLORETTE"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00DC",
                "Name": "#"
            }
        ]
    },
    "0x005F": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x002D",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x00AC",
                "Name": "#NOT SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00AC",
                "Name": "#NOT SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x005E",
                "Name": "#CIRCUMFLEX ACCENT"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x005E",
                "Name": "#CIRCUMFLEX ACCENT"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x005E",
                "Name": "#CIRCUMFLEX ACCENT"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x273F",
                "Name": "# BLACK FLORETTE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x273F",
                "Name": "# BLACK FLORETTE"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A7",
                "Name": "#"
            }
        ]
    },
    "0x0060": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22C4",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002D",
                "Name": "#HYPHEN-MINUS"
            }
        ],
        "US-ASCII-QUOTES": [
            {
                "Unicode": "0x2018",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x02cb",
                "Name": "Modifier Letter Grave Accent"
            },
            {
                "Unicode": "0x0300",
                "Name": "Combining Grave Accent"
            },
            {
                "Unicode": "0x2035",
                "Name": "Reversed Prime"
            },
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x02cb",
                "Name": "Modifier Letter Grave Accent"
            },
            {
                "Unicode": "0x0300",
                "Name": "Combining Grave Accent"
            },
            {
                "Unicode": "0x2035",
                "Name": "Reversed Prime"
            },
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x02cb",
                "Name": "Modifier Letter Grave Accent"
            },
            {
                "Unicode": "0x0300",
                "Name": "Combining Grave Accent"
            },
            {
                "Unicode": "0x2035",
                "Name": "Reversed Prime"
            },
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff40",
                "Name": "Fullwidth Grave Accent"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002D",
                "Name": "#HYPHEN-MINUS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002D",
                "Name": "#HYPHEN-MINUS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002D",
                "Name": "#HYPHEN-MINUS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002D",
                "Name": "#HYPHEN-MINUS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2740",
                "Name": "# WHITE FLORETTE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0xF8E5",
                "Name": "# radical extender # corporate char"
            }
        ],
        "stdenc": [
            {
                "Unicode": "0x2018",
                "Name": "# LEFT SINGLE QUOTATION MARK"
            }
        ],
        "symbol": [
            {
                "Unicode": "0xF8E5",
                "Name": "# RADICAL EXTENDER"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2740",
                "Name": "# WHITE FLORETTE"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00BF",
                "Name": "#"
            }
        ]
    },
    "0x0061": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0041",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002F",
                "Name": "#SOLIDUS"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00aa",
                "Name": "Feminine Ordinal Indicator"
            },
            {
                "Unicode": "0x00e0",
                "Name": "Latin Small Letter A With Grave"
            },
            {
                "Unicode": "0x00e3",
                "Name": "Latin Small Letter A With Tilde"
            },
            {
                "Unicode": "0x00e5",
                "Name": "Latin Small Letter A With Ring Above"
            },
            {
                "Unicode": "0x00e6",
                "Name": "Latin Small Ligature Ae"
            },
            {
                "Unicode": "0x0101",
                "Name": "Latin Small Letter A With Macron"
            },
            {
                "Unicode": "0x01ce",
                "Name": "Latin Small Letter A With Caron"
            },
            {
                "Unicode": "0x01df",
                "Name": "Latin Small Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00e0",
                "Name": "Latin Small Letter A With Grave"
            },
            {
                "Unicode": "0x00e1",
                "Name": "Latin Small Letter A With Acute"
            },
            {
                "Unicode": "0x00e2",
                "Name": "Latin Small Letter A With Circumflex"
            },
            {
                "Unicode": "0x00e3",
                "Name": "Latin Small Letter A With Tilde"
            },
            {
                "Unicode": "0x00e4",
                "Name": "Latin Small Letter A With Diaeresis"
            },
            {
                "Unicode": "0x00e5",
                "Name": "Latin Small Letter A With Ring Above"
            },
            {
                "Unicode": "0x0101",
                "Name": "Latin Small Letter A With Macron"
            },
            {
                "Unicode": "0x0103",
                "Name": "Latin Small Letter A With Breve"
            },
            {
                "Unicode": "0x0105",
                "Name": "Latin Small Letter A With Ogonek"
            },
            {
                "Unicode": "0x01ce",
                "Name": "Latin Small Letter A With Caron"
            },
            {
                "Unicode": "0x01df",
                "Name": "Latin Small Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0101",
                "Name": "Latin Small Letter A With Macron"
            },
            {
                "Unicode": "0x0103",
                "Name": "Latin Small Letter A With Breve"
            },
            {
                "Unicode": "0x0105",
                "Name": "Latin Small Letter A With Ogonek"
            },
            {
                "Unicode": "0x01ce",
                "Name": "Latin Small Letter A With Caron"
            },
            {
                "Unicode": "0x01df",
                "Name": "Latin Small Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0x03b1",
                "Name": "Greek Small Letter Alpha"
            },
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00e0",
                "Name": "Latin Small Letter A With Grave"
            },
            {
                "Unicode": "0x00e1",
                "Name": "Latin Small Letter A With Acute"
            },
            {
                "Unicode": "0x00e2",
                "Name": "Latin Small Letter A With Circumflex"
            },
            {
                "Unicode": "0x00e3",
                "Name": "Latin Small Letter A With Tilde"
            },
            {
                "Unicode": "0x00e4",
                "Name": "Latin Small Letter A With Diaeresis"
            },
            {
                "Unicode": "0x00e5",
                "Name": "Latin Small Letter A With Ring Above"
            },
            {
                "Unicode": "0x0101",
                "Name": "Latin Small Letter A With Macron"
            },
            {
                "Unicode": "0x0103",
                "Name": "Latin Small Letter A With Breve"
            },
            {
                "Unicode": "0x0105",
                "Name": "Latin Small Letter A With Ogonek"
            },
            {
                "Unicode": "0x01ce",
                "Name": "Latin Small Letter A With Caron"
            },
            {
                "Unicode": "0x01df",
                "Name": "Latin Small Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0101",
                "Name": "Latin Small Letter A With Macron"
            },
            {
                "Unicode": "0x0103",
                "Name": "Latin Small Letter A With Breve"
            },
            {
                "Unicode": "0x0105",
                "Name": "Latin Small Letter A With Ogonek"
            },
            {
                "Unicode": "0x01ce",
                "Name": "Latin Small Letter A With Caron"
            },
            {
                "Unicode": "0x01df",
                "Name": "Latin Small Letter A With Diaeresis And Macron"
            },
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff41",
                "Name": "Fullwidth Latin Small Letter A"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002F",
                "Name": "#SOLIDUS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002F",
                "Name": "#SOLIDUS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002F",
                "Name": "#SOLIDUS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002F",
                "Name": "#SOLIDUS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2741",
                "Name": "# EIGHT PETALLED OUTLINED BLACK FLORETTE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2423",
                "Name": "# OPEN BOX # Blank key"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B1",
                "Name": "# GREEK SMALL LETTER ALPHA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B1",
                "Name": "# GREEK SMALL LETTER ALPHA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2741",
                "Name": "# EIGHT PETALLED OUTLINED BLACK FLORETTE"
            }
        ]
    },
    "0x0062": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0042",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E2",
                "Name": "#HEBREW LETTER AYIN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0180",
                "Name": "Latin Small Letter B With Stroke"
            },
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0180",
                "Name": "Latin Small Letter B With Stroke"
            },
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0180",
                "Name": "Latin Small Letter B With Stroke"
            },
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0180",
                "Name": "Latin Small Letter B With Stroke"
            },
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0180",
                "Name": "Latin Small Letter B With Stroke"
            },
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff42",
                "Name": "Fullwidth Latin Small Letter B"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C2",
                "Name": "#LATIN CAPITAL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C2",
                "Name": "#LATIN CAPITAL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C2",
                "Name": "#LATIN CAPITAL LETTER A WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A4",
                "Name": "#GREEK CAPITAL LETTER TAU"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2742",
                "Name": "# CIRCLED OPEN CENTRE EIGHT POINTED STAR"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21DE",
                "Name": "# UPWARDS ARROW WITH DOUBLE STROKE # Page up key"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B2",
                "Name": "# GREEK SMALL LETTER BETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B2",
                "Name": "# GREEK SMALL LETTER BETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2742",
                "Name": "# CIRCLED OPEN CENTRE EIGHT POINTED STAR"
            }
        ]
    },
    "0x0063": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0043",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E3",
                "Name": "#HEBREW LETTER FINAL PE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00a2",
                "Name": "Cent Sign"
            },
            {
                "Unicode": "0x0109",
                "Name": "Latin Small Letter C With Circumflex"
            },
            {
                "Unicode": "0x010b",
                "Name": "Latin Small Letter C With Dot Above"
            },
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00e7",
                "Name": "Latin Small Letter C With Cedilla"
            },
            {
                "Unicode": "0x0107",
                "Name": "Latin Small Letter C With Acute"
            },
            {
                "Unicode": "0x0109",
                "Name": "Latin Small Letter C With Circumflex"
            },
            {
                "Unicode": "0x010b",
                "Name": "Latin Small Letter C With Dot Above"
            },
            {
                "Unicode": "0x010d",
                "Name": "Latin Small Letter C With Caron"
            },
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0107",
                "Name": "Latin Small Letter C With Acute"
            },
            {
                "Unicode": "0x0109",
                "Name": "Latin Small Letter C With Circumflex"
            },
            {
                "Unicode": "0x010b",
                "Name": "Latin Small Letter C With Dot Above"
            },
            {
                "Unicode": "0x010d",
                "Name": "Latin Small Letter C With Caron"
            },
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00e7",
                "Name": "Latin Small Letter C With Cedilla"
            },
            {
                "Unicode": "0x0107",
                "Name": "Latin Small Letter C With Acute"
            },
            {
                "Unicode": "0x0109",
                "Name": "Latin Small Letter C With Circumflex"
            },
            {
                "Unicode": "0x010b",
                "Name": "Latin Small Letter C With Dot Above"
            },
            {
                "Unicode": "0x010d",
                "Name": "Latin Small Letter C With Caron"
            },
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0107",
                "Name": "Latin Small Letter C With Acute"
            },
            {
                "Unicode": "0x0109",
                "Name": "Latin Small Letter C With Circumflex"
            },
            {
                "Unicode": "0x010b",
                "Name": "Latin Small Letter C With Dot Above"
            },
            {
                "Unicode": "0x010d",
                "Name": "Latin Small Letter C With Caron"
            },
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff43",
                "Name": "Fullwidth Latin Small Letter C"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C4",
                "Name": "#LATIN CAPITAL LETTER A WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C4",
                "Name": "#LATIN CAPITAL LETTER A WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C4",
                "Name": "#LATIN CAPITAL LETTER A WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A5",
                "Name": "#GREEK CAPITAL LETTER UPSILON"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2743",
                "Name": "# HEAVY TEARDROP-SPOKED PINWHEEL ASTERISK"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21EA",
                "Name": "# UPWARDS WHITE ARROW FROM BAR # Caps lock key"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C7",
                "Name": "# GREEK SMALL LETTER CHI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C7",
                "Name": "# GREEK SMALL LETTER CHI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2743",
                "Name": "# HEAVY TEARDROP-SPOKED PINWHEEL ASTERISK"
            }
        ]
    },
    "0x0064": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0044",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E4",
                "Name": "#HEBREW LETTER PE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x266a",
                "Name": "Eighth Note"
            },
            {
                "Unicode": "0x266b",
                "Name": "Beamed Eighth Notes"
            },
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x010f",
                "Name": "Latin Small Letter D With Caron"
            },
            {
                "Unicode": "0x0111",
                "Name": "Latin Small Letter D With Stroke"
            },
            {
                "Unicode": "0x266a",
                "Name": "Eighth Note"
            },
            {
                "Unicode": "0x266b",
                "Name": "Beamed Eighth Notes"
            },
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x010f",
                "Name": "Latin Small Letter D With Caron"
            },
            {
                "Unicode": "0x0111",
                "Name": "Latin Small Letter D With Stroke"
            },
            {
                "Unicode": "0x03b4",
                "Name": "Greek Small Letter Delta"
            },
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x010f",
                "Name": "Latin Small Letter D With Caron"
            },
            {
                "Unicode": "0x0111",
                "Name": "Latin Small Letter D With Stroke"
            },
            {
                "Unicode": "0x266a",
                "Name": "Eighth Note"
            },
            {
                "Unicode": "0x266b",
                "Name": "Beamed Eighth Notes"
            },
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x010f",
                "Name": "Latin Small Letter D With Caron"
            },
            {
                "Unicode": "0x0111",
                "Name": "Latin Small Letter D With Stroke"
            },
            {
                "Unicode": "0x266a",
                "Name": "Eighth Note"
            },
            {
                "Unicode": "0x266b",
                "Name": "Beamed Eighth Notes"
            },
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff44",
                "Name": "Fullwidth Latin Small Letter D"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C0",
                "Name": "#LATIN CAPITAL LETTER A WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C0",
                "Name": "#LATIN CAPITAL LETTER A WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C0",
                "Name": "#LATIN CAPITAL LETTER A WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A6",
                "Name": "#GREEK CAPITAL LETTER PHI"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2744",
                "Name": "# SNOWFLAKE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2190",
                "Name": "# LEFTWARDS ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B4",
                "Name": "# GREEK SMALL LETTER DELTA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B4",
                "Name": "# GREEK SMALL LETTER DELTA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2744",
                "Name": "# SNOWFLAKE"
            }
        ]
    },
    "0x0065": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0045",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E5",
                "Name": "#HEBREW LETTER FINAL TSADI"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00e8",
                "Name": "Latin Small Letter E With Grave"
            },
            {
                "Unicode": "0x00ea",
                "Name": "Latin Small Letter E With Circumflex"
            },
            {
                "Unicode": "0x0113",
                "Name": "Latin Small Letter E With Macron"
            },
            {
                "Unicode": "0x0115",
                "Name": "Latin Small Letter E With Breve"
            },
            {
                "Unicode": "0x0117",
                "Name": "Latin Small Letter E With Dot Above"
            },
            {
                "Unicode": "0x212e",
                "Name": "Estimated Symbol"
            },
            {
                "Unicode": "0x212f",
                "Name": "Script Small E"
            },
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00e8",
                "Name": "Latin Small Letter E With Grave"
            },
            {
                "Unicode": "0x00e9",
                "Name": "Latin Small Letter E With Acute"
            },
            {
                "Unicode": "0x00ea",
                "Name": "Latin Small Letter E With Circumflex"
            },
            {
                "Unicode": "0x00eb",
                "Name": "Latin Small Letter E With Diaeresis"
            },
            {
                "Unicode": "0x0113",
                "Name": "Latin Small Letter E With Macron"
            },
            {
                "Unicode": "0x0115",
                "Name": "Latin Small Letter E With Breve"
            },
            {
                "Unicode": "0x0117",
                "Name": "Latin Small Letter E With Dot Above"
            },
            {
                "Unicode": "0x0119",
                "Name": "Latin Small Letter E With Ogonek"
            },
            {
                "Unicode": "0x011b",
                "Name": "Latin Small Letter E With Caron"
            },
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0113",
                "Name": "Latin Small Letter E With Macron"
            },
            {
                "Unicode": "0x0115",
                "Name": "Latin Small Letter E With Breve"
            },
            {
                "Unicode": "0x0117",
                "Name": "Latin Small Letter E With Dot Above"
            },
            {
                "Unicode": "0x0119",
                "Name": "Latin Small Letter E With Ogonek"
            },
            {
                "Unicode": "0x011b",
                "Name": "Latin Small Letter E With Caron"
            },
            {
                "Unicode": "0x03b5",
                "Name": "Greek Small Letter Epsilon"
            },
            {
                "Unicode": "0x212e",
                "Name": "Estimated Symbol"
            },
            {
                "Unicode": "0x212f",
                "Name": "Script Small E"
            },
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00e8",
                "Name": "Latin Small Letter E With Grave"
            },
            {
                "Unicode": "0x00e9",
                "Name": "Latin Small Letter E With Acute"
            },
            {
                "Unicode": "0x00ea",
                "Name": "Latin Small Letter E With Circumflex"
            },
            {
                "Unicode": "0x00eb",
                "Name": "Latin Small Letter E With Diaeresis"
            },
            {
                "Unicode": "0x0113",
                "Name": "Latin Small Letter E With Macron"
            },
            {
                "Unicode": "0x0115",
                "Name": "Latin Small Letter E With Breve"
            },
            {
                "Unicode": "0x0117",
                "Name": "Latin Small Letter E With Dot Above"
            },
            {
                "Unicode": "0x0119",
                "Name": "Latin Small Letter E With Ogonek"
            },
            {
                "Unicode": "0x011b",
                "Name": "Latin Small Letter E With Caron"
            },
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0113",
                "Name": "Latin Small Letter E With Macron"
            },
            {
                "Unicode": "0x0115",
                "Name": "Latin Small Letter E With Breve"
            },
            {
                "Unicode": "0x0117",
                "Name": "Latin Small Letter E With Dot Above"
            },
            {
                "Unicode": "0x0119",
                "Name": "Latin Small Letter E With Ogonek"
            },
            {
                "Unicode": "0x011b",
                "Name": "Latin Small Letter E With Caron"
            },
            {
                "Unicode": "0x212e",
                "Name": "Estimated Symbol"
            },
            {
                "Unicode": "0x212f",
                "Name": "Script Small E"
            },
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff45",
                "Name": "Fullwidth Latin Small Letter E"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C1",
                "Name": "#LATIN CAPITAL LETTER A WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C1",
                "Name": "#LATIN CAPITAL LETTER A WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C1",
                "Name": "#LATIN CAPITAL LETTER A WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A7",
                "Name": "#GREEK CAPITAL LETTER CHI"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2745",
                "Name": "# TIGHT TRIFOLIATE SNOWFLAKE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2192",
                "Name": "# RIGHTWARDS ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B5",
                "Name": "# GREEK SMALL LETTER EPSILON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B5",
                "Name": "# GREEK SMALL LETTER EPSILON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2745",
                "Name": "# TIGHT TRIFOLIATE SNOWFLAKE"
            }
        ]
    },
    "0x0066": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0046",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E6",
                "Name": "#HEBREW LETTER TSADI"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0192",
                "Name": "Latin Small Letter F With Hook"
            },
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x03c6",
                "Name": "Greek Small Letter Phi"
            },
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff46",
                "Name": "Fullwidth Latin Small Letter F"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C3",
                "Name": "#LATIN CAPITAL LETTER A WITH TILDE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C3",
                "Name": "#LATIN CAPITAL LETTER A WITH TILDE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C3",
                "Name": "#LATIN CAPITAL LETTER A WITH TILDE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A8",
                "Name": "#GREEK CAPITAL LETTER PSI"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2746",
                "Name": "# HEAVY CHEVRON SNOWFLAKE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2196",
                "Name": "# NORTH WEST ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C6",
                "Name": "# GREEK SMALL LETTER PHI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C6",
                "Name": "# GREEK SMALL LETTER PHI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2746",
                "Name": "# HEAVY CHEVRON SNOWFLAKE"
            }
        ]
    },
    "0x0067": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0047",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E7",
                "Name": "#HEBREW LETTER QOF"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x011d",
                "Name": "Latin Small Letter G With Circumflex"
            },
            {
                "Unicode": "0x011f",
                "Name": "Latin Small Letter G With Breve"
            },
            {
                "Unicode": "0x0121",
                "Name": "Latin Small Letter G With Dot Above"
            },
            {
                "Unicode": "0x0123",
                "Name": "Latin Small Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e5",
                "Name": "Latin Small Letter G With Stroke"
            },
            {
                "Unicode": "0x01e7",
                "Name": "Latin Small Letter G With Caron"
            },
            {
                "Unicode": "0x0261",
                "Name": "Latin Small Letter Script G"
            },
            {
                "Unicode": "0x210a",
                "Name": "Script Small G"
            },
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x011d",
                "Name": "Latin Small Letter G With Circumflex"
            },
            {
                "Unicode": "0x011f",
                "Name": "Latin Small Letter G With Breve"
            },
            {
                "Unicode": "0x0121",
                "Name": "Latin Small Letter G With Dot Above"
            },
            {
                "Unicode": "0x0123",
                "Name": "Latin Small Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e5",
                "Name": "Latin Small Letter G With Stroke"
            },
            {
                "Unicode": "0x01e7",
                "Name": "Latin Small Letter G With Caron"
            },
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x011d",
                "Name": "Latin Small Letter G With Circumflex"
            },
            {
                "Unicode": "0x011f",
                "Name": "Latin Small Letter G With Breve"
            },
            {
                "Unicode": "0x0121",
                "Name": "Latin Small Letter G With Dot Above"
            },
            {
                "Unicode": "0x0123",
                "Name": "Latin Small Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e5",
                "Name": "Latin Small Letter G With Stroke"
            },
            {
                "Unicode": "0x01e7",
                "Name": "Latin Small Letter G With Caron"
            },
            {
                "Unicode": "0x0261",
                "Name": "Latin Small Letter Script G"
            },
            {
                "Unicode": "0x210a",
                "Name": "Script Small G"
            },
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x011d",
                "Name": "Latin Small Letter G With Circumflex"
            },
            {
                "Unicode": "0x011f",
                "Name": "Latin Small Letter G With Breve"
            },
            {
                "Unicode": "0x0121",
                "Name": "Latin Small Letter G With Dot Above"
            },
            {
                "Unicode": "0x0123",
                "Name": "Latin Small Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e5",
                "Name": "Latin Small Letter G With Stroke"
            },
            {
                "Unicode": "0x01e7",
                "Name": "Latin Small Letter G With Caron"
            },
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x011d",
                "Name": "Latin Small Letter G With Circumflex"
            },
            {
                "Unicode": "0x0121",
                "Name": "Latin Small Letter G With Dot Above"
            },
            {
                "Unicode": "0x0123",
                "Name": "Latin Small Letter G With Cedilla"
            },
            {
                "Unicode": "0x01e5",
                "Name": "Latin Small Letter G With Stroke"
            },
            {
                "Unicode": "0x01e7",
                "Name": "Latin Small Letter G With Caron"
            },
            {
                "Unicode": "0x0261",
                "Name": "Latin Small Letter Script G"
            },
            {
                "Unicode": "0x210a",
                "Name": "Script Small G"
            },
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff47",
                "Name": "Fullwidth Latin Small Letter G"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C5",
                "Name": "#LATIN CAPITAL LETTER A WITH RING ABOVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C5",
                "Name": "#LATIN CAPITAL LETTER A WITH RING ABOVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C5",
                "Name": "#LATIN CAPITAL LETTER A WITH RING ABOVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03A9",
                "Name": "#GREEK CAPITAL LETTER OMEGA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2747",
                "Name": "# SPARKLE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B3",
                "Name": "# GREEK SMALL LETTER GAMMA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B3",
                "Name": "# GREEK SMALL LETTER GAMMA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2747",
                "Name": "# SPARKLE"
            }
        ]
    },
    "0x0068": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0048",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E8",
                "Name": "#HEBREW LETTER RESH"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0125",
                "Name": "Latin Small Letter H With Circumflex"
            },
            {
                "Unicode": "0x0127",
                "Name": "Latin Small Letter H With Stroke"
            },
            {
                "Unicode": "0x04bb",
                "Name": "Cyrillic Small Letter Shha"
            },
            {
                "Unicode": "0x210e",
                "Name": "Planck Constant"
            },
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0125",
                "Name": "Latin Small Letter H With Circumflex"
            },
            {
                "Unicode": "0x0127",
                "Name": "Latin Small Letter H With Stroke"
            },
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0125",
                "Name": "Latin Small Letter H With Circumflex"
            },
            {
                "Unicode": "0x0127",
                "Name": "Latin Small Letter H With Stroke"
            },
            {
                "Unicode": "0x04bb",
                "Name": "Cyrillic Small Letter Shha"
            },
            {
                "Unicode": "0x210e",
                "Name": "Planck Constant"
            },
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0125",
                "Name": "Latin Small Letter H With Circumflex"
            },
            {
                "Unicode": "0x0127",
                "Name": "Latin Small Letter H With Stroke"
            },
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0125",
                "Name": "Latin Small Letter H With Circumflex"
            },
            {
                "Unicode": "0x0127",
                "Name": "Latin Small Letter H With Stroke"
            },
            {
                "Unicode": "0x04bb",
                "Name": "Cyrillic Small Letter Shha"
            },
            {
                "Unicode": "0x210e",
                "Name": "Planck Constant"
            },
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff48",
                "Name": "Fullwidth Latin Small Letter H"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C7",
                "Name": "#LATIN CAPITAL LETTER C WITH CEDILLA"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x005B",
                "Name": "#LEFT SQUARE BRACKET"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C7",
                "Name": "#LATIN CAPITAL LETTER C WITH CEDILLA"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03AA",
                "Name": "#GREEK CAPITAL LETTER IOTA WITH DIALYTIKA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2748",
                "Name": "# HEAVY SPARKLE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2191",
                "Name": "# UPWARDS ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B7",
                "Name": "# GREEK SMALL LETTER ETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B7",
                "Name": "# GREEK SMALL LETTER ETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2748",
                "Name": "# HEAVY SPARKLE"
            }
        ]
    },
    "0x0069": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0049",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05E9",
                "Name": "#HEBREW LETTER SHIN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00ec",
                "Name": "Latin Small Letter I With Grave"
            },
            {
                "Unicode": "0x00ef",
                "Name": "Latin Small Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0129",
                "Name": "Latin Small Letter I With Tilde"
            },
            {
                "Unicode": "0x012b",
                "Name": "Latin Small Letter I With Macron"
            },
            {
                "Unicode": "0x012d",
                "Name": "Latin Small Letter I With Breve"
            },
            {
                "Unicode": "0x012f",
                "Name": "Latin Small Letter I With Ogonek"
            },
            {
                "Unicode": "0x0131",
                "Name": "Latin Small Letter Dotless I"
            },
            {
                "Unicode": "0x01d0",
                "Name": "Latin Small Letter I With Caron"
            },
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00ec",
                "Name": "Latin Small Letter I With Grave"
            },
            {
                "Unicode": "0x00ed",
                "Name": "Latin Small Letter I With Acute"
            },
            {
                "Unicode": "0x00ee",
                "Name": "Latin Small Letter I With Circumflex"
            },
            {
                "Unicode": "0x00ef",
                "Name": "Latin Small Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0129",
                "Name": "Latin Small Letter I With Tilde"
            },
            {
                "Unicode": "0x012b",
                "Name": "Latin Small Letter I With Macron"
            },
            {
                "Unicode": "0x012d",
                "Name": "Latin Small Letter I With Breve"
            },
            {
                "Unicode": "0x012f",
                "Name": "Latin Small Letter I With Ogonek"
            },
            {
                "Unicode": "0x01d0",
                "Name": "Latin Small Letter I With Caron"
            },
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0129",
                "Name": "Latin Small Letter I With Tilde"
            },
            {
                "Unicode": "0x012b",
                "Name": "Latin Small Letter I With Macron"
            },
            {
                "Unicode": "0x012d",
                "Name": "Latin Small Letter I With Breve"
            },
            {
                "Unicode": "0x012f",
                "Name": "Latin Small Letter I With Ogonek"
            },
            {
                "Unicode": "0x0131",
                "Name": "Latin Small Letter Dotless I"
            },
            {
                "Unicode": "0x01d0",
                "Name": "Latin Small Letter I With Caron"
            },
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00ec",
                "Name": "Latin Small Letter I With Grave"
            },
            {
                "Unicode": "0x00ed",
                "Name": "Latin Small Letter I With Acute"
            },
            {
                "Unicode": "0x00ee",
                "Name": "Latin Small Letter I With Circumflex"
            },
            {
                "Unicode": "0x00ef",
                "Name": "Latin Small Letter I With Diaeresis"
            },
            {
                "Unicode": "0x0129",
                "Name": "Latin Small Letter I With Tilde"
            },
            {
                "Unicode": "0x012b",
                "Name": "Latin Small Letter I With Macron"
            },
            {
                "Unicode": "0x012d",
                "Name": "Latin Small Letter I With Breve"
            },
            {
                "Unicode": "0x012f",
                "Name": "Latin Small Letter I With Ogonek"
            },
            {
                "Unicode": "0x01d0",
                "Name": "Latin Small Letter I With Caron"
            },
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0129",
                "Name": "Latin Small Letter I With Tilde"
            },
            {
                "Unicode": "0x012b",
                "Name": "Latin Small Letter I With Macron"
            },
            {
                "Unicode": "0x012d",
                "Name": "Latin Small Letter I With Breve"
            },
            {
                "Unicode": "0x012f",
                "Name": "Latin Small Letter I With Ogonek"
            },
            {
                "Unicode": "0x01d0",
                "Name": "Latin Small Letter I With Caron"
            },
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff49",
                "Name": "Fullwidth Latin Small Letter I"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00D1",
                "Name": "#LATIN CAPITAL LETTER N WITH TILDE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00D1",
                "Name": "#LATIN CAPITAL LETTER N WITH TILDE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00D1",
                "Name": "#LATIN CAPITAL LETTER N WITH TILDE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x03AB",
                "Name": "#GREEK CAPITAL LETTER UPSILON WITH DIALYTIKA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2749",
                "Name": "# BALLOON-SPOKED ASTERISK"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2198",
                "Name": "# SOUTH EAST ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B9",
                "Name": "# GREEK SMALL LETTER IOTA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B9",
                "Name": "# GREEK SMALL LETTER IOTA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2749",
                "Name": "# BALLOON-SPOKED ASTERISK"
            }
        ]
    },
    "0x006A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x00A6",
                "Name": "#BROKEN BAR"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00A6",
                "Name": "#BROKEN BAR"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x015F",
                "Name": "#LATIN SMALL LETTER S WITH CEDILLA"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00A6",
                "Name": "#BROKEN BAR"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x007C",
                "Name": "#VERTICAL LINE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x274A",
                "Name": "# EIGHT TEARDROP-SPOKED PROPELLER ASTERISK"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2193",
                "Name": "# DOWNWARDS ARROW"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03D5",
                "Name": "# GREEK PHI SYMBOL"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03D5",
                "Name": "# GREEK PHI SYMBOL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x274A",
                "Name": "# EIGHT TEARDROP-SPOKED PROPELLER ASTERISK"
            }
        ]
    },
    "0x006B": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004B",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x002C",
                "Name": "#COMMA"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x002C",
                "Name": "#COMMA"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x002C",
                "Name": "#COMMA"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x002C",
                "Name": "#COMMA"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x002C",
                "Name": "#COMMA"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x274B",
                "Name": "# HEAVY EIGHT TEARDROP-SPOKED PROPELLER ASTERISK"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21DF",
                "Name": "# DOWNWARDS ARROW WITH DOUBLE STROKE # Page down key"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BA",
                "Name": "# GREEK SMALL LETTER KAPPA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03BA",
                "Name": "# GREEK SMALL LETTER KAPPA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x274B",
                "Name": "# HEAVY EIGHT TEARDROP-SPOKED PROPELLER ASTERISK"
            }
        ]
    },
    "0x006C": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004C",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0025",
                "Name": "#PERCENT SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0025",
                "Name": "#PERCENT SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0025",
                "Name": "#PERCENT SIGN"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0025",
                "Name": "#PERCENT SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0025",
                "Name": "#PERCENT SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25CF",
                "Name": "# BLACK CIRCLE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BB",
                "Name": "# GREEK SMALL LETTER LAMDA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03BB",
                "Name": "# GREEK SMALL LETTER LAMDA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25CF",
                "Name": "# BLACK CIRCLE"
            }
        ]
    },
    "0x006D": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004D",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x005F",
                "Name": "#LOW LINE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x005F",
                "Name": "#LOW LINE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x005F",
                "Name": "#LOW LINE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x005F",
                "Name": "#LOW LINE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x005F",
                "Name": "#LOW LINE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x274D",
                "Name": "# SHADOWED WHITE CIRCLE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0xF803",
                "Name": "# Contextual menu key symbol"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BC",
                "Name": "# GREEK SMALL LETTER MU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x00B5",
                "Name": "# MICRO SIGN"
            },
            {
                "Unicode": "0x03BC",
                "Name": "# GREEK SMALL LETTER MU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x274D",
                "Name": "# SHADOWED WHITE CIRCLE"
            }
        ]
    },
    "0x006E": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004E",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003E",
                "Name": "#GREATER-THAN SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003E",
                "Name": "#GREATER-THAN SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003E",
                "Name": "#GREATER-THAN SIGN"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003E",
                "Name": "#GREATER-THAN SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003E",
                "Name": "#GREATER-THAN SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25A0",
                "Name": "# BLACK SQUARE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BD",
                "Name": "# GREEK SMALL LETTER NU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03BD",
                "Name": "# GREEK SMALL LETTER NU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25A0",
                "Name": "# BLACK SQUARE"
            }
        ]
    },
    "0x006F": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x004F",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003F",
                "Name": "#QUESTION MARK"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003F",
                "Name": "#QUESTION MARK"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003F",
                "Name": "#QUESTION MARK"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003F",
                "Name": "#QUESTION MARK"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003F",
                "Name": "#QUESTION MARK"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x274F",
                "Name": "# LOWER RIGHT DROP-SHADOWED WHITE SQUARE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BF",
                "Name": "# GREEK SMALL LETTER OMICRON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03BF",
                "Name": "# GREEK SMALL LETTER OMICRON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x274F",
                "Name": "# LOWER RIGHT DROP-SHADOWED WHITE SQUARE"
            }
        ]
    },
    "0x0070": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0050",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x03c0",
                "Name": "Greek Small Letter Pi"
            },
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff50",
                "Name": "Fullwidth Latin Small Letter P"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00F8",
                "Name": "#LATIN SMALL LETTER O WITH STROKE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00F8",
                "Name": "#LATIN SMALL LETTER O WITH STROKE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00F8",
                "Name": "#LATIN SMALL LETTER O WITH STROKE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x00A8",
                "Name": "#DIAERESIS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2750",
                "Name": "# UPPER RIGHT DROP-SHADOWED WHITE SQUARE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C0",
                "Name": "# GREEK SMALL LETTER PI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C0",
                "Name": "# GREEK SMALL LETTER PI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2750",
                "Name": "# UPPER RIGHT DROP-SHADOWED WHITE SQUARE"
            }
        ]
    },
    "0x0071": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0051",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x05EA",
                "Name": "#HEBREW LETTER TAV"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff51",
                "Name": "Fullwidth Latin Small Letter Q"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C9",
                "Name": "#LATIN CAPITAL LETTER E WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C9",
                "Name": "#LATIN CAPITAL LETTER E WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C9",
                "Name": "#LATIN CAPITAL LETTER E WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0386",
                "Name": "#GREEK CAPITAL LETTER ALPHA WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2751",
                "Name": "# LOWER RIGHT SHADOWED WHITE SQUARE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B8",
                "Name": "# GREEK SMALL LETTER THETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B8",
                "Name": "# GREEK SMALL LETTER THETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2751",
                "Name": "# LOWER RIGHT SHADOWED WHITE SQUARE"
            }
        ]
    },
    "0x0072": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0052",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0157",
                "Name": "Latin Small Letter R With Cedilla"
            },
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0155",
                "Name": "Latin Small Letter R With Acute"
            },
            {
                "Unicode": "0x0157",
                "Name": "Latin Small Letter R With Cedilla"
            },
            {
                "Unicode": "0x0159",
                "Name": "Latin Small Letter R With Caron"
            },
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0155",
                "Name": "Latin Small Letter R With Acute"
            },
            {
                "Unicode": "0x0157",
                "Name": "Latin Small Letter R With Cedilla"
            },
            {
                "Unicode": "0x0159",
                "Name": "Latin Small Letter R With Caron"
            },
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0155",
                "Name": "Latin Small Letter R With Acute"
            },
            {
                "Unicode": "0x0157",
                "Name": "Latin Small Letter R With Cedilla"
            },
            {
                "Unicode": "0x0159",
                "Name": "Latin Small Letter R With Caron"
            },
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0155",
                "Name": "Latin Small Letter R With Acute"
            },
            {
                "Unicode": "0x0157",
                "Name": "Latin Small Letter R With Cedilla"
            },
            {
                "Unicode": "0x0159",
                "Name": "Latin Small Letter R With Caron"
            },
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff52",
                "Name": "Fullwidth Latin Small Letter R"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CA",
                "Name": "#LATIN CAPITAL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CA",
                "Name": "#LATIN CAPITAL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CA",
                "Name": "#LATIN CAPITAL LETTER E WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0388",
                "Name": "#GREEK CAPITAL LETTER EPSILON WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2752",
                "Name": "# UPPER RIGHT SHADOWED WHITE SQUARE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C1",
                "Name": "# GREEK SMALL LETTER RHO"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C1",
                "Name": "# GREEK SMALL LETTER RHO"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2752",
                "Name": "# UPPER RIGHT SHADOWED WHITE SQUARE"
            }
        ]
    },
    "0x0073": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0053",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x015d",
                "Name": "Latin Small Letter S With Circumflex"
            },
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x015b",
                "Name": "Latin Small Letter S With Acute"
            },
            {
                "Unicode": "0x015d",
                "Name": "Latin Small Letter S With Circumflex"
            },
            {
                "Unicode": "0x015f",
                "Name": "Latin Small Letter S With Cedilla"
            },
            {
                "Unicode": "0x0161",
                "Name": "Latin Small Letter S With Caron"
            },
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x015b",
                "Name": "Latin Small Letter S With Acute"
            },
            {
                "Unicode": "0x015d",
                "Name": "Latin Small Letter S With Circumflex"
            },
            {
                "Unicode": "0x015f",
                "Name": "Latin Small Letter S With Cedilla"
            },
            {
                "Unicode": "0x03c3",
                "Name": "Greek Small Letter Sigma"
            },
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x015b",
                "Name": "Latin Small Letter S With Acute"
            },
            {
                "Unicode": "0x015d",
                "Name": "Latin Small Letter S With Circumflex"
            },
            {
                "Unicode": "0x015f",
                "Name": "Latin Small Letter S With Cedilla"
            },
            {
                "Unicode": "0x0161",
                "Name": "Latin Small Letter S With Caron"
            },
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x015b",
                "Name": "Latin Small Letter S With Acute"
            },
            {
                "Unicode": "0x015d",
                "Name": "Latin Small Letter S With Circumflex"
            },
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff53",
                "Name": "Fullwidth Latin Small Letter S"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CB",
                "Name": "#LATIN CAPITAL LETTER E WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CB",
                "Name": "#LATIN CAPITAL LETTER E WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CB",
                "Name": "#LATIN CAPITAL LETTER E WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0389",
                "Name": "#GREEK CAPITAL LETTER ETA WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25B2",
                "Name": "# BLACK UP-POINTING TRIANGLE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C3",
                "Name": "# GREEK SMALL LETTER SIGMA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C3",
                "Name": "# GREEK SMALL LETTER SIGMA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25B2",
                "Name": "# BLACK UP-POINTING TRIANGLE"
            }
        ]
    },
    "0x0074": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0054",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x00A0",
                "Name": "#NO-BREAK SPACE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0167",
                "Name": "Latin Small Letter T With Stroke"
            },
            {
                "Unicode": "0x01ab",
                "Name": "Latin Small Letter T With Palatal Hook"
            },
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0163",
                "Name": "Latin Small Letter T With Cedilla"
            },
            {
                "Unicode": "0x0165",
                "Name": "Latin Small Letter T With Caron"
            },
            {
                "Unicode": "0x0167",
                "Name": "Latin Small Letter T With Stroke"
            },
            {
                "Unicode": "0x01ab",
                "Name": "Latin Small Letter T With Palatal Hook"
            },
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0163",
                "Name": "Latin Small Letter T With Cedilla"
            },
            {
                "Unicode": "0x0165",
                "Name": "Latin Small Letter T With Caron"
            },
            {
                "Unicode": "0x0167",
                "Name": "Latin Small Letter T With Stroke"
            },
            {
                "Unicode": "0x01ab",
                "Name": "Latin Small Letter T With Palatal Hook"
            },
            {
                "Unicode": "0x03c4",
                "Name": "Greek Small Letter Tau"
            },
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0163",
                "Name": "Latin Small Letter T With Cedilla"
            },
            {
                "Unicode": "0x0165",
                "Name": "Latin Small Letter T With Caron"
            },
            {
                "Unicode": "0x0167",
                "Name": "Latin Small Letter T With Stroke"
            },
            {
                "Unicode": "0x01ab",
                "Name": "Latin Small Letter T With Palatal Hook"
            },
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0163",
                "Name": "Latin Small Letter T With Cedilla"
            },
            {
                "Unicode": "0x0165",
                "Name": "Latin Small Letter T With Caron"
            },
            {
                "Unicode": "0x0167",
                "Name": "Latin Small Letter T With Stroke"
            },
            {
                "Unicode": "0x01ab",
                "Name": "Latin Small Letter T With Palatal Hook"
            },
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff54",
                "Name": "Fullwidth Latin Small Letter T"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00C8",
                "Name": "#LATIN CAPITAL LETTER E WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00C8",
                "Name": "#LATIN CAPITAL LETTER E WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00C8",
                "Name": "#LATIN CAPITAL LETTER E WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x00A0",
                "Name": "#NO-BREAK SPACE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25BC",
                "Name": "# BLACK DOWN-POINTING TRIANGLE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C4",
                "Name": "# GREEK SMALL LETTER TAU"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C4",
                "Name": "# GREEK SMALL LETTER TAU"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25BC",
                "Name": "# BLACK DOWN-POINTING TRIANGLE"
            }
        ]
    },
    "0x0075": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0055",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00f9",
                "Name": "Latin Small Letter U With Grave"
            },
            {
                "Unicode": "0x00fb",
                "Name": "Latin Small Letter U With Circumflex"
            },
            {
                "Unicode": "0x0169",
                "Name": "Latin Small Letter U With Tilde"
            },
            {
                "Unicode": "0x016b",
                "Name": "Latin Small Letter U With Macron"
            },
            {
                "Unicode": "0x016d",
                "Name": "Latin Small Letter U With Breve"
            },
            {
                "Unicode": "0x0173",
                "Name": "Latin Small Letter U With Ogonek"
            },
            {
                "Unicode": "0x01b0",
                "Name": "Latin Small Letter U With Horn"
            },
            {
                "Unicode": "0x01d4",
                "Name": "Latin Small Letter U With Caron"
            },
            {
                "Unicode": "0x01d6",
                "Name": "Latin Small Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d8",
                "Name": "Latin Small Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01da",
                "Name": "Latin Small Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01dc",
                "Name": "Latin Small Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00f9",
                "Name": "Latin Small Letter U With Grave"
            },
            {
                "Unicode": "0x00fa",
                "Name": "Latin Small Letter U With Acute"
            },
            {
                "Unicode": "0x00fb",
                "Name": "Latin Small Letter U With Circumflex"
            },
            {
                "Unicode": "0x00fc",
                "Name": "Latin Small Letter U With Diaeresis"
            },
            {
                "Unicode": "0x0169",
                "Name": "Latin Small Letter U With Tilde"
            },
            {
                "Unicode": "0x016b",
                "Name": "Latin Small Letter U With Macron"
            },
            {
                "Unicode": "0x016d",
                "Name": "Latin Small Letter U With Breve"
            },
            {
                "Unicode": "0x016f",
                "Name": "Latin Small Letter U With Ring Above"
            },
            {
                "Unicode": "0x0171",
                "Name": "Latin Small Letter U With Double Acute"
            },
            {
                "Unicode": "0x0173",
                "Name": "Latin Small Letter U With Ogonek"
            },
            {
                "Unicode": "0x01b0",
                "Name": "Latin Small Letter U With Horn"
            },
            {
                "Unicode": "0x01d4",
                "Name": "Latin Small Letter U With Caron"
            },
            {
                "Unicode": "0x01d6",
                "Name": "Latin Small Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d8",
                "Name": "Latin Small Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01da",
                "Name": "Latin Small Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01dc",
                "Name": "Latin Small Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0169",
                "Name": "Latin Small Letter U With Tilde"
            },
            {
                "Unicode": "0x016b",
                "Name": "Latin Small Letter U With Macron"
            },
            {
                "Unicode": "0x016d",
                "Name": "Latin Small Letter U With Breve"
            },
            {
                "Unicode": "0x016f",
                "Name": "Latin Small Letter U With Ring Above"
            },
            {
                "Unicode": "0x0171",
                "Name": "Latin Small Letter U With Double Acute"
            },
            {
                "Unicode": "0x0173",
                "Name": "Latin Small Letter U With Ogonek"
            },
            {
                "Unicode": "0x01b0",
                "Name": "Latin Small Letter U With Horn"
            },
            {
                "Unicode": "0x01d4",
                "Name": "Latin Small Letter U With Caron"
            },
            {
                "Unicode": "0x01d6",
                "Name": "Latin Small Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d8",
                "Name": "Latin Small Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01da",
                "Name": "Latin Small Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01dc",
                "Name": "Latin Small Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00f9",
                "Name": "Latin Small Letter U With Grave"
            },
            {
                "Unicode": "0x00fa",
                "Name": "Latin Small Letter U With Acute"
            },
            {
                "Unicode": "0x00fb",
                "Name": "Latin Small Letter U With Circumflex"
            },
            {
                "Unicode": "0x00fc",
                "Name": "Latin Small Letter U With Diaeresis"
            },
            {
                "Unicode": "0x0169",
                "Name": "Latin Small Letter U With Tilde"
            },
            {
                "Unicode": "0x016b",
                "Name": "Latin Small Letter U With Macron"
            },
            {
                "Unicode": "0x016d",
                "Name": "Latin Small Letter U With Breve"
            },
            {
                "Unicode": "0x016f",
                "Name": "Latin Small Letter U With Ring Above"
            },
            {
                "Unicode": "0x0171",
                "Name": "Latin Small Letter U With Double Acute"
            },
            {
                "Unicode": "0x0173",
                "Name": "Latin Small Letter U With Ogonek"
            },
            {
                "Unicode": "0x01b0",
                "Name": "Latin Small Letter U With Horn"
            },
            {
                "Unicode": "0x01d4",
                "Name": "Latin Small Letter U With Caron"
            },
            {
                "Unicode": "0x01d6",
                "Name": "Latin Small Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d8",
                "Name": "Latin Small Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01da",
                "Name": "Latin Small Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01dc",
                "Name": "Latin Small Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0169",
                "Name": "Latin Small Letter U With Tilde"
            },
            {
                "Unicode": "0x016b",
                "Name": "Latin Small Letter U With Macron"
            },
            {
                "Unicode": "0x016d",
                "Name": "Latin Small Letter U With Breve"
            },
            {
                "Unicode": "0x016f",
                "Name": "Latin Small Letter U With Ring Above"
            },
            {
                "Unicode": "0x0171",
                "Name": "Latin Small Letter U With Double Acute"
            },
            {
                "Unicode": "0x0173",
                "Name": "Latin Small Letter U With Ogonek"
            },
            {
                "Unicode": "0x01b0",
                "Name": "Latin Small Letter U With Horn"
            },
            {
                "Unicode": "0x01d4",
                "Name": "Latin Small Letter U With Caron"
            },
            {
                "Unicode": "0x01d6",
                "Name": "Latin Small Letter U With Diaeresis And Macron"
            },
            {
                "Unicode": "0x01d8",
                "Name": "Latin Small Letter U With Diaeresis And Acute"
            },
            {
                "Unicode": "0x01da",
                "Name": "Latin Small Letter U With Diaeresis And Caron"
            },
            {
                "Unicode": "0x01dc",
                "Name": "Latin Small Letter U With Diaeresis And Grave"
            },
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff55",
                "Name": "Fullwidth Latin Small Letter U"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CD",
                "Name": "#LATIN CAPITAL LETTER I WITH ACUTE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CD",
                "Name": "#LATIN CAPITAL LETTER I WITH ACUTE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CD",
                "Name": "#LATIN CAPITAL LETTER I WITH ACUTE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x038A",
                "Name": "#GREEK CAPITAL LETTER IOTA WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25C6",
                "Name": "# BLACK DIAMOND"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C5",
                "Name": "# GREEK SMALL LETTER UPSILON"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C5",
                "Name": "# GREEK SMALL LETTER UPSILON"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25C6",
                "Name": "# BLACK DIAMOND"
            }
        ]
    },
    "0x0076": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0056",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2193",
                "Name": "Downwards Arrow"
            },
            {
                "Unicode": "0x221a",
                "Name": "Square Root"
            },
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x221a",
                "Name": "Square Root"
            },
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2193",
                "Name": "Downwards Arrow"
            },
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2193",
                "Name": "Downwards Arrow"
            },
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff56",
                "Name": "Fullwidth Latin Small Letter V"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CE",
                "Name": "#LATIN CAPITAL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CE",
                "Name": "#LATIN CAPITAL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CE",
                "Name": "#LATIN CAPITAL LETTER I WITH CIRCUMFLEX"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x038C",
                "Name": "#GREEK CAPITAL LETTER OMICRON WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2756",
                "Name": "# BLACK DIAMOND MINUS WHITE X"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03D6",
                "Name": "# GREEK PI SYMBOL"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03D6",
                "Name": "# GREEK PI SYMBOL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2756",
                "Name": "# BLACK DIAMOND MINUS WHITE X"
            }
        ]
    },
    "0x0077": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0057",
                "Name": "#"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x0175",
                "Name": "Latin Small Letter W With Circumflex"
            },
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0175",
                "Name": "Latin Small Letter W With Circumflex"
            },
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0175",
                "Name": "Latin Small Letter W With Circumflex"
            },
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0175",
                "Name": "Latin Small Letter W With Circumflex"
            },
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0175",
                "Name": "Latin Small Letter W With Circumflex"
            },
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff57",
                "Name": "Fullwidth Latin Small Letter W"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CF",
                "Name": "#LATIN CAPITAL LETTER I WITH DIAERESIS"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CF",
                "Name": "#LATIN CAPITAL LETTER I WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CF",
                "Name": "#LATIN CAPITAL LETTER I WITH DIAERESIS"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x038E",
                "Name": "#GREEK CAPITAL LETTER UPSILON WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x25D7",
                "Name": "# RIGHT HALF BLACK CIRCLE"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C9",
                "Name": "# GREEK SMALL LETTER OMEGA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C9",
                "Name": "# GREEK SMALL LETTER OMEGA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x25D7",
                "Name": "# RIGHT HALF BLACK CIRCLE"
            }
        ]
    },
    "0x0078": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0058",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x2017",
                "Name": "#DOUBLE LOW LINE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff58",
                "Name": "Fullwidth Latin Small Letter X"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x00CC",
                "Name": "#LATIN CAPITAL LETTER I WITH GRAVE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00CC",
                "Name": "#LATIN CAPITAL LETTER I WITH GRAVE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x00CC",
                "Name": "#LATIN CAPITAL LETTER I WITH GRAVE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x038F",
                "Name": "#GREEK CAPITAL LETTER OMEGA WITH TONOS"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2758",
                "Name": "# LIGHT VERTICAL BAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03BE",
                "Name": "# GREEK SMALL LETTER XI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03BE",
                "Name": "# GREEK SMALL LETTER XI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2758",
                "Name": "# LIGHT VERTICAL BAR"
            }
        ]
    },
    "0x0079": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0059",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0060",
                "Name": "#GRAVE ACCENT"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00ff",
                "Name": "Latin Small Letter Y With Diaeresis"
            },
            {
                "Unicode": "0x0177",
                "Name": "Latin Small Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00fd",
                "Name": "Latin Small Letter Y With Acute"
            },
            {
                "Unicode": "0x00ff",
                "Name": "Latin Small Letter Y With Diaeresis"
            },
            {
                "Unicode": "0x0177",
                "Name": "Latin Small Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0177",
                "Name": "Latin Small Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00fd",
                "Name": "Latin Small Letter Y With Acute"
            },
            {
                "Unicode": "0x00ff",
                "Name": "Latin Small Letter Y With Diaeresis"
            },
            {
                "Unicode": "0x0177",
                "Name": "Latin Small Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x00fd",
                "Name": "Latin Small Letter Y With Acute"
            },
            {
                "Unicode": "0x0177",
                "Name": "Latin Small Letter Y With Circumflex"
            },
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff59",
                "Name": "Fullwidth Latin Small Letter Y"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0060",
                "Name": "#GRAVE ACCENT"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0131",
                "Name": "#LATIN SMALL LETTER DOTLESS I"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0060",
                "Name": "#GRAVE ACCENT"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0060",
                "Name": "#GRAVE ACCENT"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2759",
                "Name": "# MEDIUM VERTICAL BAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03C8",
                "Name": "# GREEK SMALL LETTER PSI"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03C8",
                "Name": "# GREEK SMALL LETTER PSI"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2759",
                "Name": "# MEDIUM VERTICAL BAR"
            }
        ]
    },
    "0x007A": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x005A",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003A",
                "Name": "#COLON"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003A",
                "Name": "#COLON"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003A",
                "Name": "#COLON"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003A",
                "Name": "#COLON"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003A",
                "Name": "#COLON"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x275A",
                "Name": "# HEAVY VERTICAL BAR"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x03B6",
                "Name": "# GREEK SMALL LETTER ZETA"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x03B6",
                "Name": "# GREEK SMALL LETTER ZETA"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x275A",
                "Name": "# HEAVY VERTICAL BAR"
            }
        ]
    },
    "0x007C": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x22A3",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x0040",
                "Name": "#COMMERCIAL AT"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0040",
                "Name": "#COMMERCIAL AT"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x015E",
                "Name": "#LATIN CAPITAL LETTER S WITH CEDILLA"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0040",
                "Name": "#COMMERCIAL AT"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0040",
                "Name": "#COMMERCIAL AT"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x275C",
                "Name": "# HEAVY SINGLE COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x275C",
                "Name": "# HEAVY SINGLE COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00F6",
                "Name": "#"
            }
        ]
    },
    "0x007E": {
        "APL-ISO-IR-68": [
            {
                "Unicode": "0x0024",
                "Name": "#"
            }
        ],
        "CP424": [
            {
                "Unicode": "0x003D",
                "Name": "#EQUALS SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x003D",
                "Name": "#EQUALS SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x003D",
                "Name": "#EQUALS SIGN"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x003D",
                "Name": "#EQUALS SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x003D",
                "Name": "#EQUALS SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x275E",
                "Name": "# HEAVY DOUBLE COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "SYMBOL": [
            {
                "Unicode": "0x223C",
                "Name": "# TILDE OPERATOR"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x223C",
                "Name": "# TILDE OPERATOR"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x275E",
                "Name": "# HEAVY DOUBLE COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00FC",
                "Name": "#"
            }
        ]
    },
    "0x0004": {
        "CP424": [
            {
                "Unicode": "0x009C",
                "Name": "#SELECT"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2666",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2666",
                "Name": "Black Diamond Suit"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x009C",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x009C",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x009C",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x009C",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2324",
                "Name": "# UP ARROWHEAD BETWEEN TWO HORIZONTAL BARS # Enter key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E8",
                "Name": "#"
            }
        ]
    },
    "0x0005": {
        "CP424": [
            {
                "Unicode": "0x0009",
                "Name": "#HORIZONTAL TABULATION"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2663",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2663",
                "Name": "Black Club Suit"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0009",
                "Name": "#HORIZONTAL TABULATION"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0009",
                "Name": "#HORIZONTAL TABULATION"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0009",
                "Name": "#HORIZONTAL TABULATION"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0009",
                "Name": "#HORIZONTAL TABULATION"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E7",
                "Name": "# UPWARDS WHITE ARROW # Shift key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E9",
                "Name": "#"
            }
        ]
    },
    "0x0006": {
        "CP424": [
            {
                "Unicode": "0x0086",
                "Name": "#REQUIRED NEW LINE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2660",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2660",
                "Name": "Black Spade Suit"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0086",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0086",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0086",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0086",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2303",
                "Name": "# UP ARROWHEAD # Control key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00F9",
                "Name": "#"
            }
        ]
    },
    "0x0007": {
        "CP424": [
            {
                "Unicode": "0x007F",
                "Name": "#DELETE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2022",
                "Name": "--"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x007F",
                "Name": "#DELETE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x007F",
                "Name": "#DELETE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x007F",
                "Name": "#DELETE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x007F",
                "Name": "#DELETE"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2325",
                "Name": "# OPTION KEY # Option key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00EC",
                "Name": "#"
            }
        ]
    },
    "0x0008": {
        "CP424": [
            {
                "Unicode": "0x0097",
                "Name": "#GRAPHIC ESCAPE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x25D8",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x25d8",
                "Name": "Inverse Bullet"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0097",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0097",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0097",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0097",
                "Name": "#CONTROL"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00F2",
                "Name": "#"
            }
        ]
    },
    "0x0009": {
        "CP424": [
            {
                "Unicode": "0x008D",
                "Name": "#SUPERSCRIPT"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x25CB",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x25cb",
                "Name": "White Circle"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008D",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008D",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008D",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008D",
                "Name": "#CONTROL"
            }
        ],
        " duplicates mapping for 0x61": [
            {
                "Unicode": "0x2423",
                "Name": "# OPEN BOX # Space key (Mac OS X mapping"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E7",
                "Name": "#"
            }
        ]
    },
    "0x000A": {
        "CP424": [
            {
                "Unicode": "0x008E",
                "Name": "#REPEAT"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x25D9",
                "Name": "--"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008E",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008E",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008E",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008E",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2326",
                "Name": "# ERASE TO THE RIGHT # Delete right (right-to-left text)"
            }
        ]
    },
    "0x0014": {
        "CP424": [
            {
                "Unicode": "0x009D",
                "Name": "#RESTORE/ENABLE PRESENTATION"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x00B6",
                "Name": "14"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x00b6",
                "Name": "Pilcrow Sign"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x009D",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x009D",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x009D",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x009D",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0xF8FF",
                "Name": "# Apple logo"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x039B",
                "Name": "#"
            }
        ]
    },
    "0x0015": {
        "CP424": [
            {
                "Unicode": "0x0085",
                "Name": "#NEW LINE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x00A7",
                "Name": "15"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x00a7",
                "Name": "Section Sign"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0085",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0085",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0085",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0085",
                "Name": "#CONTROL"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x03A9",
                "Name": "#"
            }
        ]
    },
    "0x0016": {
        "CP424": [
            {
                "Unicode": "0x0008",
                "Name": "#BACKSPACE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x25AC",
                "Name": "16"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x25ac",
                "Name": "Black Rectangle"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0008",
                "Name": "#BACKSPACE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0008",
                "Name": "#BACKSPACE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0008",
                "Name": "#BACKSPACE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0008",
                "Name": "#BACKSPACE"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x03A0",
                "Name": "#"
            }
        ]
    },
    "0x0017": {
        "CP424": [
            {
                "Unicode": "0x0087",
                "Name": "#PROGRAM OPERATOR COMMUNICATION"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x21A8",
                "Name": "17"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x21a8",
                "Name": "Up Down Arrow With Base"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0087",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0087",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0087",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0087",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x232B",
                "Name": "# ERASE TO THE LEFT # Delete left (left-to-right text)"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x03A8",
                "Name": "#"
            }
        ]
    },
    "0x001A": {
        "CP424": [
            {
                "Unicode": "0x0092",
                "Name": "#UNIT BACK SPACE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2192",
                "Name": "1A"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0092",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0092",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0092",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0092",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E2",
                "Name": "# RIGHTWARDS DASHED ARROW"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x039E",
                "Name": "#"
            }
        ]
    },
    "0x001B": {
        "CP424": [
            {
                "Unicode": "0x008F",
                "Name": "#CUSTOMER USE ONE"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2190",
                "Name": "1B"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008F",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008F",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008F",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008F",
                "Name": "#CONTROL"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x238B",
                "Name": "# BROKEN CIRCLE WITH NORTHWEST ARROW # Escape key; for Unicode 3.0 and later"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A0",
                "Name": "#"
            }
        ]
    },
    "0x0020": {
        "CP424": [
            {
                "Unicode": "0x0080",
                "Name": "#DIGIT SELECT"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2000",
                "Name": "En Quad"
            },
            {
                "Unicode": "0x2001",
                "Name": "Em Quad"
            },
            {
                "Unicode": "0x2002",
                "Name": "En Space"
            },
            {
                "Unicode": "0x2003",
                "Name": "Em Space"
            },
            {
                "Unicode": "0x2004",
                "Name": "Three-Per-Em Space"
            },
            {
                "Unicode": "0x2005",
                "Name": "Four-Per-Em Space"
            },
            {
                "Unicode": "0x2006",
                "Name": "Six-Per-Em Space"
            },
            {
                "Unicode": "0x3000",
                "Name": "Ideographic Space"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2000",
                "Name": "En Quad"
            },
            {
                "Unicode": "0x2001",
                "Name": "Em Quad"
            },
            {
                "Unicode": "0x2002",
                "Name": "En Space"
            },
            {
                "Unicode": "0x2003",
                "Name": "Em Space"
            },
            {
                "Unicode": "0x2004",
                "Name": "Three-Per-Em Space"
            },
            {
                "Unicode": "0x2005",
                "Name": "Four-Per-Em Space"
            },
            {
                "Unicode": "0x2006",
                "Name": "Six-Per-Em Space"
            },
            {
                "Unicode": "0x3000",
                "Name": "Ideographic Space"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2000",
                "Name": "En Quad"
            },
            {
                "Unicode": "0x2001",
                "Name": "Em Quad"
            },
            {
                "Unicode": "0x2002",
                "Name": "En Space"
            },
            {
                "Unicode": "0x2003",
                "Name": "Em Space"
            },
            {
                "Unicode": "0x2004",
                "Name": "Three-Per-Em Space"
            },
            {
                "Unicode": "0x2005",
                "Name": "Four-Per-Em Space"
            },
            {
                "Unicode": "0x2006",
                "Name": "Six-Per-Em Space"
            },
            {
                "Unicode": "0x3000",
                "Name": "Ideographic Space"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0080",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0080",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0080",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0080",
                "Name": "#CONTROL"
            }
        ],
        "stdenc": [
            {
                "Unicode": "0x00A0",
                "Name": "# NO-BREAK SPACE"
            }
        ],
        "symbol": [
            {
                "Unicode": "0x00A0",
                "Name": "# NO-BREAK SPACE"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x00A0",
                "Name": "# NO-BREAK SPACE"
            }
        ]
    },
    "0x002C": {
        "CP424": [
            {
                "Unicode": "0x008C",
                "Name": "#MODIFY FIELD ATTRIBUTE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x008C",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x008C",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x008C",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x008C",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x270C",
                "Name": "# VICTORY HAND"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x270C",
                "Name": "# VICTORY HAND"
            }
        ]
    },
    "0x002E": {
        "CP424": [
            {
                "Unicode": "0x0006",
                "Name": "#ACKNOWLEDGE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0006",
                "Name": "#ACKNOWLEDGE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0006",
                "Name": "#ACKNOWLEDGE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0006",
                "Name": "#ACKNOWLEDGE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0006",
                "Name": "#ACKNOWLEDGE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x270E",
                "Name": "# LOWER RIGHT PENCIL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x270E",
                "Name": "# LOWER RIGHT PENCIL"
            }
        ]
    },
    "0x002F": {
        "CP424": [
            {
                "Unicode": "0x0007",
                "Name": "#BELL"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0007",
                "Name": "#BELL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0007",
                "Name": "#BELL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0007",
                "Name": "#BELL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0007",
                "Name": "#BELL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x270F",
                "Name": "# PENCIL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x270F",
                "Name": "# PENCIL"
            }
        ]
    },
    "0x0030": {
        "CP424": [
            {
                "Unicode": "0x0090",
                "Name": "#<reserved>"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2080",
                "Name": "Subscript Zero"
            },
            {
                "Unicode": "0x25cb",
                "Name": "White Circle"
            },
            {
                "Unicode": "0x25d9",
                "Name": "Inverse White Circle"
            },
            {
                "Unicode": "0x263c",
                "Name": "White Sun With Rays"
            },
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x25cb",
                "Name": "White Circle"
            },
            {
                "Unicode": "0x25d9",
                "Name": "Inverse White Circle"
            },
            {
                "Unicode": "0x263c",
                "Name": "White Sun With Rays"
            },
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2080",
                "Name": "Subscript Zero"
            },
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x25cb",
                "Name": "White Circle"
            },
            {
                "Unicode": "0x25d9",
                "Name": "Inverse White Circle"
            },
            {
                "Unicode": "0x263c",
                "Name": "White Sun With Rays"
            },
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2081",
                "Name": "Subscript One"
            },
            {
                "Unicode": "0x25cb",
                "Name": "White Circle"
            },
            {
                "Unicode": "0x25d9",
                "Name": "Inverse White Circle"
            },
            {
                "Unicode": "0x263c",
                "Name": "White Sun With Rays"
            },
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff10",
                "Name": "Fullwidth Digit Zero"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0090",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0090",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0090",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0090",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2710",
                "Name": "# UPPER RIGHT PENCIL"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2710",
                "Name": "# UPPER RIGHT PENCIL"
            }
        ]
    },
    "0x0031": {
        "CP424": [
            {
                "Unicode": "0x0091",
                "Name": "#<reserved>"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00b9",
                "Name": "Superscript One"
            },
            {
                "Unicode": "0x00bc",
                "Name": "Vulgar Fraction One Quarter"
            },
            {
                "Unicode": "0x00bd",
                "Name": "Vulgar Fraction One Half"
            },
            {
                "Unicode": "0x2081",
                "Name": "Subscript One"
            },
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2081",
                "Name": "Subscript One"
            },
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff11",
                "Name": "Fullwidth Digit One"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0091",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0091",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0091",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0091",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2711",
                "Name": "# WHITE NIB"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2711",
                "Name": "# WHITE NIB"
            }
        ]
    },
    "0x0032": {
        "CP424": [
            {
                "Unicode": "0x0016",
                "Name": "#SYNCHRONOUS IDLE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00b2",
                "Name": "Superscript Two"
            },
            {
                "Unicode": "0x2082",
                "Name": "Subscript Two"
            },
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2082",
                "Name": "Subscript Two"
            },
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff12",
                "Name": "Fullwidth Digit Two"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0016",
                "Name": "#SYNCHRONOUS IDLE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0016",
                "Name": "#SYNCHRONOUS IDLE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0016",
                "Name": "#SYNCHRONOUS IDLE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0016",
                "Name": "#SYNCHRONOUS IDLE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2712",
                "Name": "# BLACK NIB"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2712",
                "Name": "# BLACK NIB"
            }
        ]
    },
    "0x0033": {
        "CP424": [
            {
                "Unicode": "0x0093",
                "Name": "#INDEX RETURN"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x00b3",
                "Name": "Superscript Three"
            },
            {
                "Unicode": "0x00be",
                "Name": "Vulgar Fraction Three Quarters"
            },
            {
                "Unicode": "0x2083",
                "Name": "Subscript Three"
            },
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2083",
                "Name": "Subscript Three"
            },
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff13",
                "Name": "Fullwidth Digit Three"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0093",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0093",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0093",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0093",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2713",
                "Name": "# CHECK MARK"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2713",
                "Name": "# CHECK MARK"
            }
        ]
    },
    "0x0034": {
        "CP424": [
            {
                "Unicode": "0x0094",
                "Name": "#PRESENTATION POSITION"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2074",
                "Name": "Superscript Four"
            },
            {
                "Unicode": "0x2084",
                "Name": "Subscript Four"
            },
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2074",
                "Name": "Superscript Four"
            },
            {
                "Unicode": "0x2084",
                "Name": "Subscript Four"
            },
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2074",
                "Name": "Superscript Four"
            },
            {
                "Unicode": "0x2084",
                "Name": "Subscript Four"
            },
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff14",
                "Name": "Fullwidth Digit Four"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0094",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0094",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0094",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0094",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2714",
                "Name": "# HEAVY CHECK MARK"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2714",
                "Name": "# HEAVY CHECK MARK"
            }
        ]
    },
    "0x0035": {
        "CP424": [
            {
                "Unicode": "0x0095",
                "Name": "#TRANSPARENT"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2075",
                "Name": "Superscript Five"
            },
            {
                "Unicode": "0x2085",
                "Name": "Subscript Five"
            },
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2075",
                "Name": "Superscript Five"
            },
            {
                "Unicode": "0x2085",
                "Name": "Subscript Five"
            },
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2075",
                "Name": "Superscript Five"
            },
            {
                "Unicode": "0x2085",
                "Name": "Subscript Five"
            },
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff15",
                "Name": "Fullwidth Digit Five"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0095",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0095",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0095",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0095",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2715",
                "Name": "# MULTIPLICATION X"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2715",
                "Name": "# MULTIPLICATION X"
            }
        ]
    },
    "0x0036": {
        "CP424": [
            {
                "Unicode": "0x0096",
                "Name": "#NUMERIC BACKSPACE"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2076",
                "Name": "Superscript Six"
            },
            {
                "Unicode": "0x2086",
                "Name": "Subscript Six"
            },
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2076",
                "Name": "Superscript Six"
            },
            {
                "Unicode": "0x2086",
                "Name": "Subscript Six"
            },
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2076",
                "Name": "Superscript Six"
            },
            {
                "Unicode": "0x2086",
                "Name": "Subscript Six"
            },
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff16",
                "Name": "Fullwidth Digit Six"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0096",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0096",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0096",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0096",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2716",
                "Name": "# HEAVY MULTIPLICATION X"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2716",
                "Name": "# HEAVY MULTIPLICATION X"
            }
        ]
    },
    "0x0037": {
        "CP424": [
            {
                "Unicode": "0x0004",
                "Name": "#END OF TRANSMISSION"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2077",
                "Name": "Superscript Seven"
            },
            {
                "Unicode": "0x2087",
                "Name": "Subscript Seven"
            },
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2077",
                "Name": "Superscript Seven"
            },
            {
                "Unicode": "0x2087",
                "Name": "Subscript Seven"
            },
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2077",
                "Name": "Superscript Seven"
            },
            {
                "Unicode": "0x2087",
                "Name": "Subscript Seven"
            },
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff17",
                "Name": "Fullwidth Digit Seven"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0004",
                "Name": "#END OF TRANSMISSION"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0004",
                "Name": "#END OF TRANSMISSION"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0004",
                "Name": "#END OF TRANSMISSION"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0004",
                "Name": "#END OF TRANSMISSION"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2717",
                "Name": "# BALLOT X"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2717",
                "Name": "# BALLOT X"
            }
        ]
    },
    "0x0038": {
        "CP424": [
            {
                "Unicode": "0x0098",
                "Name": "#SUBSCRIPT"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2078",
                "Name": "Superscript Eight"
            },
            {
                "Unicode": "0x2088",
                "Name": "Subscript Eight"
            },
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2078",
                "Name": "Superscript Eight"
            },
            {
                "Unicode": "0x2088",
                "Name": "Subscript Eight"
            },
            {
                "Unicode": "0x221e",
                "Name": "Infinity"
            },
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2078",
                "Name": "Superscript Eight"
            },
            {
                "Unicode": "0x2088",
                "Name": "Subscript Eight"
            },
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff18",
                "Name": "Fullwidth Digit Eight"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0098",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0098",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0098",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0098",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2718",
                "Name": "# HEAVY BALLOT X"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2718",
                "Name": "# HEAVY BALLOT X"
            }
        ]
    },
    "0x0039": {
        "CP424": [
            {
                "Unicode": "0x0099",
                "Name": "#INDENT TABULATION"
            }
        ],
        "windows-1250": [
            {
                "Unicode": "0x2089",
                "Name": "Subscript Nine"
            },
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2089",
                "Name": "Subscript Nine"
            },
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2089",
                "Name": "Subscript Nine"
            },
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff19",
                "Name": "Fullwidth Digit Nine"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0099",
                "Name": "#CONTROL"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0099",
                "Name": "#CONTROL"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0099",
                "Name": "#CONTROL"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0099",
                "Name": "#CONTROL"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x2719",
                "Name": "# OUTLINED GREEK CROSS"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x2719",
                "Name": "# OUTLINED GREEK CROSS"
            }
        ]
    },
    "0x007B": {
        "CP424": [
            {
                "Unicode": "0x0023",
                "Name": "#NUMBER SIGN"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0023",
                "Name": "#NUMBER SIGN"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00D6",
                "Name": "#LATIN CAPITAL LETTER O WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0023",
                "Name": "#NUMBER SIGN"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0023",
                "Name": "#NUMBER SIGN"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x275B",
                "Name": "# HEAVY SINGLE TURNED COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x275B",
                "Name": "# HEAVY SINGLE TURNED COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E4",
                "Name": "#"
            }
        ]
    },
    "0x007D": {
        "CP424": [
            {
                "Unicode": "0x0027",
                "Name": "#APOSTROPHE"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0027",
                "Name": "#APOSTROPHE"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x0027",
                "Name": "#APOSTROPHE"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0027",
                "Name": "#APOSTROPHE"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0027",
                "Name": "#APOSTROPHE"
            }
        ],
        "DINGBATS": [
            {
                "Unicode": "0x275D",
                "Name": "# HEAVY DOUBLE TURNED COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "zdingbat": [
            {
                "Unicode": "0x275D",
                "Name": "# HEAVY DOUBLE TURNED COMMA QUOTATION MARK ORNAMENT"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00F1",
                "Name": "#"
            }
        ]
    },
    "0x007F": {
        "CP424": [
            {
                "Unicode": "0x0022",
                "Name": "#QUOTATION MARK"
            }
        ],
        "IBMGRAPH": [
            {
                "Unicode": "0x2302",
                "Name": "7F"
            }
        ],
        "CP037": [
            {
                "Unicode": "0x0022",
                "Name": "#QUOTATION MARK"
            }
        ],
        "CP1026": [
            {
                "Unicode": "0x00DC",
                "Name": "#LATIN CAPITAL LETTER U WITH DIAERESIS"
            }
        ],
        "CP500": [
            {
                "Unicode": "0x0022",
                "Name": "#QUOTATION MARK"
            }
        ],
        "CP875": [
            {
                "Unicode": "0x0022",
                "Name": "#QUOTATION MARK"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E0",
                "Name": "#"
            }
        ]
    },
    "0x0013": {
        "IBMGRAPH": [
            {
                "Unicode": "0x203C",
                "Name": "13"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x203c",
                "Name": "Double Exclamation Mark"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x25C6",
                "Name": "# BLACK DIAMOND"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x0393",
                "Name": "#"
            }
        ]
    },
    "0x0018": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2191",
                "Name": "18"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2191",
                "Name": "Upwards Arrow"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E0",
                "Name": "# LEFTWARDS DASHED ARROW"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x03A3",
                "Name": "#"
            }
        ]
    },
    "0x0019": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2193",
                "Name": "19"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2193",
                "Name": "Downwards Arrow"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E1",
                "Name": "# UPWARDS DASHED ARROW"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x0398",
                "Name": "#"
            }
        ]
    },
    "0x001D": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2194",
                "Name": "1D"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E6",
                "Name": "#"
            }
        ]
    },
    "0x0012": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2195",
                "Name": "12"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2195",
                "Name": "Up Down Arrow"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2713",
                "Name": "# CHECK MARK"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x03A6",
                "Name": "#"
            }
        ]
    },
    "0x001C": {
        "IBMGRAPH": [
            {
                "Unicode": "0x221F",
                "Name": "1C"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2327",
                "Name": "# X IN A RECTANGLE BOX # Clear key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00C6",
                "Name": "#"
            }
        ]
    },
    "0x001E": {
        "IBMGRAPH": [
            {
                "Unicode": "0x25B2",
                "Name": "1E"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00DF",
                "Name": "#"
            }
        ]
    },
    "0x0010": {
        "IBMGRAPH": [
            {
                "Unicode": "0x25BA",
                "Name": "10"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x25ba",
                "Name": "Black Right-Pointing Pointer"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E3",
                "Name": "# DOWNWARDS DASHED ARROW"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x0394",
                "Name": "#"
            }
        ]
    },
    "0x001F": {
        "IBMGRAPH": [
            {
                "Unicode": "0x25BC",
                "Name": "1F"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00C9",
                "Name": "#"
            }
        ]
    },
    "0x0011": {
        "IBMGRAPH": [
            {
                "Unicode": "0x25C4",
                "Name": "11"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x25c4",
                "Name": "Black Left-Pointing Pointer"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x2318",
                "Name": "# PLACE OF INTEREST SIGN # Command key"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x005F",
                "Name": "#"
            }
        ]
    },
    "0x0001": {
        "IBMGRAPH": [
            {
                "Unicode": "0x263A",
                "Name": "01"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x263a",
                "Name": "White Smiling Face"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A3",
                "Name": "#"
            }
        ]
    },
    "0x0002": {
        "IBMGRAPH": [
            {
                "Unicode": "0x263B",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x263b",
                "Name": "Black Smiling Face"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E5",
                "Name": "# RIGHTWARDS ARROW TO BAR # Tab right (left-to-right text)"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x0024",
                "Name": "#"
            }
        ]
    },
    "0x000F": {
        "IBMGRAPH": [
            {
                "Unicode": "0x263C",
                "Name": "04"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0xF802",
                "Name": "# lower left pencil"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00E5",
                "Name": "#"
            }
        ]
    },
    "0x000C": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2640",
                "Name": "--"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21AA",
                "Name": "# RIGHTWARDS ARROW WITH HOOK # Return key (right-to-left text)"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00F8",
                "Name": "#"
            }
        ]
    },
    "0x000B": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2642",
                "Name": "--"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21A9",
                "Name": "# LEFTWARDS ARROW WITH HOOK # Return key (left-to-right text)"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00D8",
                "Name": "#"
            }
        ]
    },
    "0x0003": {
        "IBMGRAPH": [
            {
                "Unicode": "0x2665",
                "Name": "--"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0x2665",
                "Name": "Black Heart Suit"
            }
        ],
        "KEYBOARD": [
            {
                "Unicode": "0x21E4",
                "Name": "# LEFTWARDS ARROW TO BAR # Tab left (right-to-left text)"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00A5",
                "Name": "#"
            }
        ]
    },
    "0x000D": {
        "IBMGRAPH": [
            {
                "Unicode": "0x266A",
                "Name": "02"
            }
        ]
    },
    "0x000E": {
        "IBMGRAPH": [
            {
                "Unicode": "0x266B",
                "Name": "03"
            }
        ],
        "GSM0338": [
            {
                "Unicode": "0x00C5",
                "Name": "#"
            }
        ]
    },
    "0x004c": {
        "windows-1250": [
            {
                "Unicode": "0x00a3",
                "Name": "Pound Sign"
            },
            {
                "Unicode": "0x013b",
                "Name": "Latin Capital Letter L With Cedilla"
            },
            {
                "Unicode": "0x2112",
                "Name": "Script Capital L"
            },
            {
                "Unicode": "0x221f",
                "Name": "Right Angle"
            },
            {
                "Unicode": "0x2514",
                "Name": "Box Drawings Light Up And Right"
            },
            {
                "Unicode": "0x255a",
                "Name": "Box Drawings Double Up And Right"
            },
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0139",
                "Name": "Latin Capital Letter L With Acute"
            },
            {
                "Unicode": "0x013b",
                "Name": "Latin Capital Letter L With Cedilla"
            },
            {
                "Unicode": "0x013d",
                "Name": "Latin Capital Letter L With Caron"
            },
            {
                "Unicode": "0x0141",
                "Name": "Latin Capital Letter L With Stroke"
            },
            {
                "Unicode": "0x221f",
                "Name": "Right Angle"
            },
            {
                "Unicode": "0x2514",
                "Name": "Box Drawings Light Up And Right"
            },
            {
                "Unicode": "0x2558",
                "Name": "Box Drawings Up Single And Right Double"
            },
            {
                "Unicode": "0x2559",
                "Name": "Box Drawings Up Double And Right Single"
            },
            {
                "Unicode": "0x255a",
                "Name": "Box Drawings Double Up And Right"
            },
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0139",
                "Name": "Latin Capital Letter L With Acute"
            },
            {
                "Unicode": "0x013b",
                "Name": "Latin Capital Letter L With Cedilla"
            },
            {
                "Unicode": "0x013d",
                "Name": "Latin Capital Letter L With Caron"
            },
            {
                "Unicode": "0x0141",
                "Name": "Latin Capital Letter L With Stroke"
            },
            {
                "Unicode": "0x2112",
                "Name": "Script Capital L"
            },
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0139",
                "Name": "Latin Capital Letter L With Acute"
            },
            {
                "Unicode": "0x013b",
                "Name": "Latin Capital Letter L With Cedilla"
            },
            {
                "Unicode": "0x013d",
                "Name": "Latin Capital Letter L With Caron"
            },
            {
                "Unicode": "0x0141",
                "Name": "Latin Capital Letter L With Stroke"
            },
            {
                "Unicode": "0x221f",
                "Name": "Right Angle"
            },
            {
                "Unicode": "0x2514",
                "Name": "Box Drawings Light Up And Right"
            },
            {
                "Unicode": "0x255a",
                "Name": "Box Drawings Double Up And Right"
            },
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0139",
                "Name": "Latin Capital Letter L With Acute"
            },
            {
                "Unicode": "0x013b",
                "Name": "Latin Capital Letter L With Cedilla"
            },
            {
                "Unicode": "0x013d",
                "Name": "Latin Capital Letter L With Caron"
            },
            {
                "Unicode": "0x0141",
                "Name": "Latin Capital Letter L With Stroke"
            },
            {
                "Unicode": "0x2112",
                "Name": "Script Capital L"
            },
            {
                "Unicode": "0x221f",
                "Name": "Right Angle"
            },
            {
                "Unicode": "0x2514",
                "Name": "Box Drawings Light Up And Right"
            },
            {
                "Unicode": "0x255a",
                "Name": "Box Drawings Double Up And Right"
            },
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2c",
                "Name": "Fullwidth Latin Capital Letter L"
            }
        ]
    },
    "0x006f": {
        "windows-1250": [
            {
                "Unicode": "0x00ba",
                "Name": "Masculine Ordinal Indicator"
            },
            {
                "Unicode": "0x00f2",
                "Name": "Latin Small Letter O With Grave"
            },
            {
                "Unicode": "0x00f5",
                "Name": "Latin Small Letter O With Tilde"
            },
            {
                "Unicode": "0x00f8",
                "Name": "Latin Small Letter O With Stroke"
            },
            {
                "Unicode": "0x014d",
                "Name": "Latin Small Letter O With Macron"
            },
            {
                "Unicode": "0x014f",
                "Name": "Latin Small Letter O With Breve"
            },
            {
                "Unicode": "0x0153",
                "Name": "Latin Small Ligature Oe"
            },
            {
                "Unicode": "0x01a1",
                "Name": "Latin Small Letter O With Horn"
            },
            {
                "Unicode": "0x01d2",
                "Name": "Latin Small Letter O With Caron"
            },
            {
                "Unicode": "0x01eb",
                "Name": "Latin Small Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ed",
                "Name": "Latin Small Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x2134",
                "Name": "Script Small O"
            },
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00f2",
                "Name": "Latin Small Letter O With Grave"
            },
            {
                "Unicode": "0x00f3",
                "Name": "Latin Small Letter O With Acute"
            },
            {
                "Unicode": "0x00f4",
                "Name": "Latin Small Letter O With Circumflex"
            },
            {
                "Unicode": "0x00f5",
                "Name": "Latin Small Letter O With Tilde"
            },
            {
                "Unicode": "0x00f6",
                "Name": "Latin Small Letter O With Diaeresis"
            },
            {
                "Unicode": "0x00f8",
                "Name": "Latin Small Letter O With Stroke"
            },
            {
                "Unicode": "0x014d",
                "Name": "Latin Small Letter O With Macron"
            },
            {
                "Unicode": "0x014f",
                "Name": "Latin Small Letter O With Breve"
            },
            {
                "Unicode": "0x0151",
                "Name": "Latin Small Letter O With Double Acute"
            },
            {
                "Unicode": "0x01a1",
                "Name": "Latin Small Letter O With Horn"
            },
            {
                "Unicode": "0x01d2",
                "Name": "Latin Small Letter O With Caron"
            },
            {
                "Unicode": "0x01eb",
                "Name": "Latin Small Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ed",
                "Name": "Latin Small Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x014d",
                "Name": "Latin Small Letter O With Macron"
            },
            {
                "Unicode": "0x014f",
                "Name": "Latin Small Letter O With Breve"
            },
            {
                "Unicode": "0x0151",
                "Name": "Latin Small Letter O With Double Acute"
            },
            {
                "Unicode": "0x01a1",
                "Name": "Latin Small Letter O With Horn"
            },
            {
                "Unicode": "0x01d2",
                "Name": "Latin Small Letter O With Caron"
            },
            {
                "Unicode": "0x01eb",
                "Name": "Latin Small Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ed",
                "Name": "Latin Small Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x2134",
                "Name": "Script Small O"
            },
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00f2",
                "Name": "Latin Small Letter O With Grave"
            },
            {
                "Unicode": "0x00f3",
                "Name": "Latin Small Letter O With Acute"
            },
            {
                "Unicode": "0x00f4",
                "Name": "Latin Small Letter O With Circumflex"
            },
            {
                "Unicode": "0x00f5",
                "Name": "Latin Small Letter O With Tilde"
            },
            {
                "Unicode": "0x00f6",
                "Name": "Latin Small Letter O With Diaeresis"
            },
            {
                "Unicode": "0x00f8",
                "Name": "Latin Small Letter O With Stroke"
            },
            {
                "Unicode": "0x014d",
                "Name": "Latin Small Letter O With Macron"
            },
            {
                "Unicode": "0x014f",
                "Name": "Latin Small Letter O With Breve"
            },
            {
                "Unicode": "0x0151",
                "Name": "Latin Small Letter O With Double Acute"
            },
            {
                "Unicode": "0x01a1",
                "Name": "Latin Small Letter O With Horn"
            },
            {
                "Unicode": "0x01d2",
                "Name": "Latin Small Letter O With Caron"
            },
            {
                "Unicode": "0x01eb",
                "Name": "Latin Small Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ed",
                "Name": "Latin Small Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x014d",
                "Name": "Latin Small Letter O With Macron"
            },
            {
                "Unicode": "0x014f",
                "Name": "Latin Small Letter O With Breve"
            },
            {
                "Unicode": "0x0151",
                "Name": "Latin Small Letter O With Double Acute"
            },
            {
                "Unicode": "0x01a1",
                "Name": "Latin Small Letter O With Horn"
            },
            {
                "Unicode": "0x01d2",
                "Name": "Latin Small Letter O With Caron"
            },
            {
                "Unicode": "0x01eb",
                "Name": "Latin Small Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ed",
                "Name": "Latin Small Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x2134",
                "Name": "Script Small O"
            },
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4f",
                "Name": "Fullwidth Latin Small Letter O"
            }
        ]
    },
    "0x003f": {
        "windows-1250": [
            {
                "Unicode": "0x00bf",
                "Name": "Inverted Question Mark"
            },
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1f",
                "Name": "Fullwidth Question Mark"
            }
        ]
    },
    "0x004e": {
        "windows-1250": [
            {
                "Unicode": "0x00d1",
                "Name": "Latin Capital Letter N With Tilde"
            },
            {
                "Unicode": "0x0145",
                "Name": "Latin Capital Letter N With Cedilla"
            },
            {
                "Unicode": "0x2115",
                "Name": "Double-Struck Capital N"
            },
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00d1",
                "Name": "Latin Capital Letter N With Tilde"
            },
            {
                "Unicode": "0x0143",
                "Name": "Latin Capital Letter N With Acute"
            },
            {
                "Unicode": "0x0145",
                "Name": "Latin Capital Letter N With Cedilla"
            },
            {
                "Unicode": "0x0147",
                "Name": "Latin Capital Letter N With Caron"
            },
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0143",
                "Name": "Latin Capital Letter N With Acute"
            },
            {
                "Unicode": "0x0145",
                "Name": "Latin Capital Letter N With Cedilla"
            },
            {
                "Unicode": "0x0147",
                "Name": "Latin Capital Letter N With Caron"
            },
            {
                "Unicode": "0x2115",
                "Name": "Double-Struck Capital N"
            },
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00d1",
                "Name": "Latin Capital Letter N With Tilde"
            },
            {
                "Unicode": "0x0143",
                "Name": "Latin Capital Letter N With Acute"
            },
            {
                "Unicode": "0x0145",
                "Name": "Latin Capital Letter N With Cedilla"
            },
            {
                "Unicode": "0x0147",
                "Name": "Latin Capital Letter N With Caron"
            },
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0143",
                "Name": "Latin Capital Letter N With Acute"
            },
            {
                "Unicode": "0x0145",
                "Name": "Latin Capital Letter N With Cedilla"
            },
            {
                "Unicode": "0x0147",
                "Name": "Latin Capital Letter N With Caron"
            },
            {
                "Unicode": "0x2115",
                "Name": "Double-Struck Capital N"
            },
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2e",
                "Name": "Fullwidth Latin Capital Letter N"
            }
        ]
    },
    "0x004f": {
        "windows-1250": [
            {
                "Unicode": "0x00d2",
                "Name": "Latin Capital Letter O With Grave"
            },
            {
                "Unicode": "0x00d5",
                "Name": "Latin Capital Letter O With Tilde"
            },
            {
                "Unicode": "0x00d8",
                "Name": "Latin Capital Letter O With Stroke"
            },
            {
                "Unicode": "0x014c",
                "Name": "Latin Capital Letter O With Macron"
            },
            {
                "Unicode": "0x014e",
                "Name": "Latin Capital Letter O With Breve"
            },
            {
                "Unicode": "0x0152",
                "Name": "Latin Capital Ligature Oe"
            },
            {
                "Unicode": "0x019f",
                "Name": "Latin Capital Letter O With Middle Tilde"
            },
            {
                "Unicode": "0x01a0",
                "Name": "Latin Capital Letter O With Horn"
            },
            {
                "Unicode": "0x01d1",
                "Name": "Latin Capital Letter O With Caron"
            },
            {
                "Unicode": "0x01ea",
                "Name": "Latin Capital Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ec",
                "Name": "Latin Capital Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00d2",
                "Name": "Latin Capital Letter O With Grave"
            },
            {
                "Unicode": "0x00d3",
                "Name": "Latin Capital Letter O With Acute"
            },
            {
                "Unicode": "0x00d4",
                "Name": "Latin Capital Letter O With Circumflex"
            },
            {
                "Unicode": "0x00d5",
                "Name": "Latin Capital Letter O With Tilde"
            },
            {
                "Unicode": "0x00d6",
                "Name": "Latin Capital Letter O With Diaeresis"
            },
            {
                "Unicode": "0x00d8",
                "Name": "Latin Capital Letter O With Stroke"
            },
            {
                "Unicode": "0x014c",
                "Name": "Latin Capital Letter O With Macron"
            },
            {
                "Unicode": "0x014e",
                "Name": "Latin Capital Letter O With Breve"
            },
            {
                "Unicode": "0x0150",
                "Name": "Latin Capital Letter O With Double Acute"
            },
            {
                "Unicode": "0x019f",
                "Name": "Latin Capital Letter O With Middle Tilde"
            },
            {
                "Unicode": "0x01a0",
                "Name": "Latin Capital Letter O With Horn"
            },
            {
                "Unicode": "0x01d1",
                "Name": "Latin Capital Letter O With Caron"
            },
            {
                "Unicode": "0x01ea",
                "Name": "Latin Capital Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ec",
                "Name": "Latin Capital Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x263a",
                "Name": "White Smiling Face"
            },
            {
                "Unicode": "0x263b",
                "Name": "Black Smiling Face"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x014c",
                "Name": "Latin Capital Letter O With Macron"
            },
            {
                "Unicode": "0x014e",
                "Name": "Latin Capital Letter O With Breve"
            },
            {
                "Unicode": "0x0150",
                "Name": "Latin Capital Letter O With Double Acute"
            },
            {
                "Unicode": "0x019f",
                "Name": "Latin Capital Letter O With Middle Tilde"
            },
            {
                "Unicode": "0x01a0",
                "Name": "Latin Capital Letter O With Horn"
            },
            {
                "Unicode": "0x01d1",
                "Name": "Latin Capital Letter O With Caron"
            },
            {
                "Unicode": "0x01ea",
                "Name": "Latin Capital Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ec",
                "Name": "Latin Capital Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x03a9",
                "Name": "Greek Capital Letter Omega"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00d2",
                "Name": "Latin Capital Letter O With Grave"
            },
            {
                "Unicode": "0x00d3",
                "Name": "Latin Capital Letter O With Acute"
            },
            {
                "Unicode": "0x00d4",
                "Name": "Latin Capital Letter O With Circumflex"
            },
            {
                "Unicode": "0x00d5",
                "Name": "Latin Capital Letter O With Tilde"
            },
            {
                "Unicode": "0x00d6",
                "Name": "Latin Capital Letter O With Diaeresis"
            },
            {
                "Unicode": "0x00d8",
                "Name": "Latin Capital Letter O With Stroke"
            },
            {
                "Unicode": "0x014c",
                "Name": "Latin Capital Letter O With Macron"
            },
            {
                "Unicode": "0x014e",
                "Name": "Latin Capital Letter O With Breve"
            },
            {
                "Unicode": "0x0150",
                "Name": "Latin Capital Letter O With Double Acute"
            },
            {
                "Unicode": "0x019f",
                "Name": "Latin Capital Letter O With Middle Tilde"
            },
            {
                "Unicode": "0x01a0",
                "Name": "Latin Capital Letter O With Horn"
            },
            {
                "Unicode": "0x01d1",
                "Name": "Latin Capital Letter O With Caron"
            },
            {
                "Unicode": "0x01ea",
                "Name": "Latin Capital Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ec",
                "Name": "Latin Capital Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x263a",
                "Name": "White Smiling Face"
            },
            {
                "Unicode": "0x263b",
                "Name": "Black Smiling Face"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x014c",
                "Name": "Latin Capital Letter O With Macron"
            },
            {
                "Unicode": "0x014e",
                "Name": "Latin Capital Letter O With Breve"
            },
            {
                "Unicode": "0x0150",
                "Name": "Latin Capital Letter O With Double Acute"
            },
            {
                "Unicode": "0x019f",
                "Name": "Latin Capital Letter O With Middle Tilde"
            },
            {
                "Unicode": "0x01a0",
                "Name": "Latin Capital Letter O With Horn"
            },
            {
                "Unicode": "0x01d1",
                "Name": "Latin Capital Letter O With Caron"
            },
            {
                "Unicode": "0x01ea",
                "Name": "Latin Capital Letter O With Ogonek"
            },
            {
                "Unicode": "0x01ec",
                "Name": "Latin Capital Letter O With Ogonek And Macron"
            },
            {
                "Unicode": "0x263a",
                "Name": "White Smiling Face"
            },
            {
                "Unicode": "0x263b",
                "Name": "Black Smiling Face"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0x00d4",
                "Name": "O Circumflex -> O(#25995)"
            },
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2f",
                "Name": "Fullwidth Latin Capital Letter O"
            }
        ]
    },
    "0x006e": {
        "windows-1250": [
            {
                "Unicode": "0x00f1",
                "Name": "Latin Small Letter N With Tilde"
            },
            {
                "Unicode": "0x0146",
                "Name": "Latin Small Letter N With Cedilla"
            },
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x00f1",
                "Name": "Latin Small Letter N With Tilde"
            },
            {
                "Unicode": "0x0144",
                "Name": "Latin Small Letter N With Acute"
            },
            {
                "Unicode": "0x0146",
                "Name": "Latin Small Letter N With Cedilla"
            },
            {
                "Unicode": "0x0148",
                "Name": "Latin Small Letter N With Caron"
            },
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0144",
                "Name": "Latin Small Letter N With Acute"
            },
            {
                "Unicode": "0x0146",
                "Name": "Latin Small Letter N With Cedilla"
            },
            {
                "Unicode": "0x0148",
                "Name": "Latin Small Letter N With Caron"
            },
            {
                "Unicode": "0x207f",
                "Name": "Superscript Latin Small Letter N"
            },
            {
                "Unicode": "0x2229",
                "Name": "Intersection"
            },
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00f1",
                "Name": "Latin Small Letter N With Tilde"
            },
            {
                "Unicode": "0x0144",
                "Name": "Latin Small Letter N With Acute"
            },
            {
                "Unicode": "0x0146",
                "Name": "Latin Small Letter N With Cedilla"
            },
            {
                "Unicode": "0x0148",
                "Name": "Latin Small Letter N With Caron"
            },
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0144",
                "Name": "Latin Small Letter N With Acute"
            },
            {
                "Unicode": "0x0146",
                "Name": "Latin Small Letter N With Cedilla"
            },
            {
                "Unicode": "0x0148",
                "Name": "Latin Small Letter N With Caron"
            },
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4e",
                "Name": "Fullwidth Latin Small Letter N"
            }
        ]
    },
    "0x004a": {
        "windows-1250": [
            {
                "Unicode": "0x0134",
                "Name": "Latin Capital Letter J With Circumflex"
            },
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0134",
                "Name": "Latin Capital Letter J With Circumflex"
            },
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0134",
                "Name": "Latin Capital Letter J With Circumflex"
            },
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0134",
                "Name": "Latin Capital Letter J With Circumflex"
            },
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0134",
                "Name": "Latin Capital Letter J With Circumflex"
            },
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2a",
                "Name": "Fullwidth Latin Capital Letter J"
            }
        ]
    },
    "0x006a": {
        "windows-1250": [
            {
                "Unicode": "0x0135",
                "Name": "Latin Small Letter J With Circumflex"
            },
            {
                "Unicode": "0x01f0",
                "Name": "Latin Small Letter J With Caron"
            },
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0135",
                "Name": "Latin Small Letter J With Circumflex"
            },
            {
                "Unicode": "0x01f0",
                "Name": "Latin Small Letter J With Caron"
            },
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0135",
                "Name": "Latin Small Letter J With Circumflex"
            },
            {
                "Unicode": "0x01f0",
                "Name": "Latin Small Letter J With Caron"
            },
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0135",
                "Name": "Latin Small Letter J With Circumflex"
            },
            {
                "Unicode": "0x01f0",
                "Name": "Latin Small Letter J With Caron"
            },
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0135",
                "Name": "Latin Small Letter J With Circumflex"
            },
            {
                "Unicode": "0x01f0",
                "Name": "Latin Small Letter J With Caron"
            },
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4a",
                "Name": "Fullwidth Latin Small Letter J"
            }
        ]
    },
    "0x004b": {
        "windows-1250": [
            {
                "Unicode": "0x0136",
                "Name": "Latin Capital Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e8",
                "Name": "Latin Capital Letter K With Caron"
            },
            {
                "Unicode": "0x212a",
                "Name": "Kelvin Sign"
            },
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0136",
                "Name": "Latin Capital Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e8",
                "Name": "Latin Capital Letter K With Caron"
            },
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0136",
                "Name": "Latin Capital Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e8",
                "Name": "Latin Capital Letter K With Caron"
            },
            {
                "Unicode": "0x212a",
                "Name": "Kelvin Sign"
            },
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0136",
                "Name": "Latin Capital Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e8",
                "Name": "Latin Capital Letter K With Caron"
            },
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0136",
                "Name": "Latin Capital Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e8",
                "Name": "Latin Capital Letter K With Caron"
            },
            {
                "Unicode": "0x212a",
                "Name": "Kelvin Sign"
            },
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2b",
                "Name": "Fullwidth Latin Capital Letter K"
            }
        ]
    },
    "0x006b": {
        "windows-1250": [
            {
                "Unicode": "0x0137",
                "Name": "Latin Small Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e9",
                "Name": "Latin Small Letter K With Caron"
            },
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0137",
                "Name": "Latin Small Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e9",
                "Name": "Latin Small Letter K With Caron"
            },
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0137",
                "Name": "Latin Small Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e9",
                "Name": "Latin Small Letter K With Caron"
            },
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0137",
                "Name": "Latin Small Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e9",
                "Name": "Latin Small Letter K With Caron"
            },
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0137",
                "Name": "Latin Small Letter K With Cedilla"
            },
            {
                "Unicode": "0x01e9",
                "Name": "Latin Small Letter K With Caron"
            },
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4b",
                "Name": "Fullwidth Latin Small Letter K"
            }
        ]
    },
    "0x006c": {
        "windows-1250": [
            {
                "Unicode": "0x013c",
                "Name": "Latin Small Letter L With Cedilla"
            },
            {
                "Unicode": "0x019a",
                "Name": "Latin Small Letter L With Bar"
            },
            {
                "Unicode": "0x2113",
                "Name": "Script Small L"
            },
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x013a",
                "Name": "Latin Small Letter L With Acute"
            },
            {
                "Unicode": "0x013c",
                "Name": "Latin Small Letter L With Cedilla"
            },
            {
                "Unicode": "0x013e",
                "Name": "Latin Small Letter L With Caron"
            },
            {
                "Unicode": "0x0142",
                "Name": "Latin Small Letter L With Stroke"
            },
            {
                "Unicode": "0x019a",
                "Name": "Latin Small Letter L With Bar"
            },
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x013a",
                "Name": "Latin Small Letter L With Acute"
            },
            {
                "Unicode": "0x013c",
                "Name": "Latin Small Letter L With Cedilla"
            },
            {
                "Unicode": "0x013e",
                "Name": "Latin Small Letter L With Caron"
            },
            {
                "Unicode": "0x0142",
                "Name": "Latin Small Letter L With Stroke"
            },
            {
                "Unicode": "0x019a",
                "Name": "Latin Small Letter L With Bar"
            },
            {
                "Unicode": "0x2113",
                "Name": "Script Small L"
            },
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x013a",
                "Name": "Latin Small Letter L With Acute"
            },
            {
                "Unicode": "0x013c",
                "Name": "Latin Small Letter L With Cedilla"
            },
            {
                "Unicode": "0x013e",
                "Name": "Latin Small Letter L With Caron"
            },
            {
                "Unicode": "0x0142",
                "Name": "Latin Small Letter L With Stroke"
            },
            {
                "Unicode": "0x019a",
                "Name": "Latin Small Letter L With Bar"
            },
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x013a",
                "Name": "Latin Small Letter L With Acute"
            },
            {
                "Unicode": "0x013c",
                "Name": "Latin Small Letter L With Cedilla"
            },
            {
                "Unicode": "0x013e",
                "Name": "Latin Small Letter L With Caron"
            },
            {
                "Unicode": "0x0142",
                "Name": "Latin Small Letter L With Stroke"
            },
            {
                "Unicode": "0x019a",
                "Name": "Latin Small Letter L With Bar"
            },
            {
                "Unicode": "0x2113",
                "Name": "Script Small L"
            },
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4c",
                "Name": "Fullwidth Latin Small Letter L"
            }
        ]
    },
    "0x007a": {
        "windows-1250": [
            {
                "Unicode": "0x01b6",
                "Name": "Latin Small Letter Z With Stroke"
            },
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x017a",
                "Name": "Latin Small Letter Z With Acute"
            },
            {
                "Unicode": "0x017c",
                "Name": "Latin Small Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017e",
                "Name": "Latin Small Letter Z With Caron"
            },
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x017a",
                "Name": "Latin Small Letter Z With Acute"
            },
            {
                "Unicode": "0x017c",
                "Name": "Latin Small Letter Z With Dot Above"
            },
            {
                "Unicode": "0x01b6",
                "Name": "Latin Small Letter Z With Stroke"
            },
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x017a",
                "Name": "Latin Small Letter Z With Acute"
            },
            {
                "Unicode": "0x017c",
                "Name": "Latin Small Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017e",
                "Name": "Latin Small Letter Z With Caron"
            },
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x017a",
                "Name": "Latin Small Letter Z With Acute"
            },
            {
                "Unicode": "0x017c",
                "Name": "Latin Small Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017e",
                "Name": "Latin Small Letter Z With Caron"
            },
            {
                "Unicode": "0x01b6",
                "Name": "Latin Small Letter Z With Stroke"
            },
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff5a",
                "Name": "Fullwidth Latin Small Letter Z"
            }
        ]
    },
    "0x007c": {
        "windows-1250": [
            {
                "Unicode": "0x01c0",
                "Name": "Latin Letter Dental Click"
            },
            {
                "Unicode": "0x2195",
                "Name": "Up Down Arrow"
            },
            {
                "Unicode": "0x21a8",
                "Name": "Up Down Arrow With Base"
            },
            {
                "Unicode": "0x2223",
                "Name": "Divides"
            },
            {
                "Unicode": "0x2758",
                "Name": "Light Vertical Bar"
            },
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x01c0",
                "Name": "Latin Letter Dental Click"
            },
            {
                "Unicode": "0x2223",
                "Name": "Divides"
            },
            {
                "Unicode": "0x2758",
                "Name": "Light Vertical Bar"
            },
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x01c0",
                "Name": "Latin Letter Dental Click"
            },
            {
                "Unicode": "0x2195",
                "Name": "Up Down Arrow"
            },
            {
                "Unicode": "0x21a8",
                "Name": "Up Down Arrow With Base"
            },
            {
                "Unicode": "0x2223",
                "Name": "Divides"
            },
            {
                "Unicode": "0x2758",
                "Name": "Light Vertical Bar"
            },
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff5c",
                "Name": "Fullwidth Vertical Line"
            }
        ]
    },
    "0x005e": {
        "windows-1250": [
            {
                "Unicode": "0x02c4",
                "Name": "Modifier Letter Up Arrowhead"
            },
            {
                "Unicode": "0x02c6",
                "Name": "Modifier Letter Circumflex Accent"
            },
            {
                "Unicode": "0x0302",
                "Name": "Combining Circumflex Accent"
            },
            {
                "Unicode": "0x2191",
                "Name": "Upwards Arrow"
            },
            {
                "Unicode": "0x2303",
                "Name": "Up Arrowhead"
            },
            {
                "Unicode": "0x25b2",
                "Name": "Black Up-Pointing Triangle"
            },
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2191",
                "Name": "Upwards Arrow"
            },
            {
                "Unicode": "0x25b2",
                "Name": "Black Up-Pointing Triangle"
            },
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x02c4",
                "Name": "Modifier Letter Up Arrowhead"
            },
            {
                "Unicode": "0x0302",
                "Name": "Combining Circumflex Accent"
            },
            {
                "Unicode": "0x2303",
                "Name": "Up Arrowhead"
            },
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2191",
                "Name": "Upwards Arrow"
            },
            {
                "Unicode": "0x25b2",
                "Name": "Black Up-Pointing Triangle"
            },
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x02c4",
                "Name": "Modifier Letter Up Arrowhead"
            },
            {
                "Unicode": "0x02c7",
                "Name": "Caron"
            },
            {
                "Unicode": "0x02d8",
                "Name": "Circumflex Accent"
            },
            {
                "Unicode": "0x0302",
                "Name": "Combining Circumflex Accent"
            },
            {
                "Unicode": "0x2191",
                "Name": "Upwards Arrow"
            },
            {
                "Unicode": "0x2303",
                "Name": "Up Arrowhead"
            },
            {
                "Unicode": "0x25b2",
                "Name": "Black Up-Pointing Triangle"
            },
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3e",
                "Name": "Fullwidth Circumflex Accent"
            }
        ]
    },
    "0x005f": {
        "windows-1250": [
            {
                "Unicode": "0x02cd",
                "Name": "Modifier Letter Low Macron"
            },
            {
                "Unicode": "0x0331",
                "Name": "Combining Macron Below"
            },
            {
                "Unicode": "0x0332",
                "Name": "Combining Low Line"
            },
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x02cd",
                "Name": "Modifier Letter Low Macron"
            },
            {
                "Unicode": "0x0331",
                "Name": "Combining Macron Below"
            },
            {
                "Unicode": "0x0332",
                "Name": "Combining Low Line"
            },
            {
                "Unicode": "0x2584",
                "Name": "Lower Half Block"
            },
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x02cd",
                "Name": "Modifier Letter Low Macron"
            },
            {
                "Unicode": "0x0331",
                "Name": "Combining Macron Below"
            },
            {
                "Unicode": "0x0332",
                "Name": "Combining Low Line"
            },
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3f",
                "Name": "Fullwidth Low Line"
            }
        ]
    },
    "0x007e": {
        "windows-1250": [
            {
                "Unicode": "0x02dc",
                "Name": "Small Tilde"
            },
            {
                "Unicode": "0x0303",
                "Name": "Combining Tilde"
            },
            {
                "Unicode": "0x223c",
                "Name": "Tilde Operator"
            },
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0303",
                "Name": "Combining Tilde"
            },
            {
                "Unicode": "0x223c",
                "Name": "Tilde Operator"
            },
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x223c",
                "Name": "Tilde Operator"
            },
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff5e",
                "Name": "Fullwidth Tilde"
            }
        ]
    },
    "0x003b": {
        "windows-1250": [
            {
                "Unicode": "0x037e",
                "Name": "Greek Question Mark"
            },
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x037e",
                "Name": "Greek Question Mark"
            },
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x037e",
                "Name": "Greek Question Mark(Best-fit)(#28094)"
            },
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1b",
                "Name": "Fullwidth Semicolon"
            }
        ]
    },
    "0x003a": {
        "windows-1250": [
            {
                "Unicode": "0x0589",
                "Name": "Armenian Full Stop"
            },
            {
                "Unicode": "0x2236",
                "Name": "Ratio"
            },
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0589",
                "Name": "Armenian Full Stop"
            },
            {
                "Unicode": "0x2236",
                "Name": "Ratio"
            },
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0589",
                "Name": "Armenian Full Stop"
            },
            {
                "Unicode": "0x2236",
                "Name": "Ratio"
            },
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1a",
                "Name": "Fullwidth Colon"
            }
        ]
    },
    "0x002d": {
        "windows-1250": [
            {
                "Unicode": "0x2010",
                "Name": "Hyphen"
            },
            {
                "Unicode": "0x2011",
                "Name": "Non-Breaking Hyphen"
            },
            {
                "Unicode": "0x2194",
                "Name": "Left Right Arrow"
            },
            {
                "Unicode": "0x2212",
                "Name": "Minus Sign"
            },
            {
                "Unicode": "0x2502",
                "Name": "Box Drawings Light Vertical"
            },
            {
                "Unicode": "0x250c",
                "Name": "Box Drawings Light Down And Right"
            },
            {
                "Unicode": "0x2518",
                "Name": "Box Drawings Light Up And Left"
            },
            {
                "Unicode": "0x2554",
                "Name": "Box Drawings Double Down And Right"
            },
            {
                "Unicode": "0x255d",
                "Name": "Box Drawings Double Up And Left"
            },
            {
                "Unicode": "0x2580",
                "Name": "Upper Half Block"
            },
            {
                "Unicode": "0x2584",
                "Name": "Lower Half Block"
            },
            {
                "Unicode": "0x2588",
                "Name": "Full Block"
            },
            {
                "Unicode": "0x2591",
                "Name": "Light Shade"
            },
            {
                "Unicode": "0x2592",
                "Name": "Medium Shade"
            },
            {
                "Unicode": "0x2593",
                "Name": "Dark Shade"
            },
            {
                "Unicode": "0x25ac",
                "Name": "Black Rectangle"
            },
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2194",
                "Name": "Left Right Arrow"
            },
            {
                "Unicode": "0x2500",
                "Name": "Box Drawings Light Horizontal"
            },
            {
                "Unicode": "0x250c",
                "Name": "Box Drawings Light Down And Right"
            },
            {
                "Unicode": "0x2518",
                "Name": "Box Drawings Light Up And Left"
            },
            {
                "Unicode": "0x2552",
                "Name": "Box Drawings Down Single And Right Double"
            },
            {
                "Unicode": "0x255b",
                "Name": "Box Drawings Up Single And Left Double"
            },
            {
                "Unicode": "0x255c",
                "Name": "Box Drawings Up Double And Left Single"
            },
            {
                "Unicode": "0x255d",
                "Name": "Box Drawings Double Up And Left"
            },
            {
                "Unicode": "0x2580",
                "Name": "Upper Half Block"
            },
            {
                "Unicode": "0x2584",
                "Name": "Lower Half Block"
            },
            {
                "Unicode": "0x2588",
                "Name": "Full Block"
            },
            {
                "Unicode": "0x2591",
                "Name": "Light Shade"
            },
            {
                "Unicode": "0x2592",
                "Name": "Medium Shade"
            },
            {
                "Unicode": "0x2593",
                "Name": "Dark Shade"
            },
            {
                "Unicode": "0x25ac",
                "Name": "Black Rectangle"
            },
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2010",
                "Name": "Hyphen"
            },
            {
                "Unicode": "0x2011",
                "Name": "Non-Breaking Hyphen"
            },
            {
                "Unicode": "0x2212",
                "Name": "Minus Sign"
            },
            {
                "Unicode": "0x2500",
                "Name": "Box Drawings Light Horizontal"
            },
            {
                "Unicode": "0x252c",
                "Name": "Box Drawings Light Down And Horizontal"
            },
            {
                "Unicode": "0x2534",
                "Name": "Box Drawings Light Up And Horizontal"
            },
            {
                "Unicode": "0x2550",
                "Name": "Box Drawings Double Horizontal"
            },
            {
                "Unicode": "0x2564",
                "Name": "Box Drawings Down Single And Horizontal Double"
            },
            {
                "Unicode": "0x2565",
                "Name": "Box Drawings Down Double And Horizontal Single"
            },
            {
                "Unicode": "0x2566",
                "Name": "Box Drawings Double Down And Horizontal"
            },
            {
                "Unicode": "0x2567",
                "Name": "Box Drawings Up Single And Horizontal Double"
            },
            {
                "Unicode": "0x2568",
                "Name": "Box Drawings Up Double And Horizontal Single"
            },
            {
                "Unicode": "0x2569",
                "Name": "Box Drawings Double Up And Horizontal"
            },
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2194",
                "Name": "Left Right Arrow"
            },
            {
                "Unicode": "0x2500",
                "Name": "Box Drawings Light Horizontal"
            },
            {
                "Unicode": "0x250c",
                "Name": "Box Drawings Light Down And Right"
            },
            {
                "Unicode": "0x2518",
                "Name": "Box Drawings Light Up And Left"
            },
            {
                "Unicode": "0x2554",
                "Name": "Box Drawings Double Down And Right"
            },
            {
                "Unicode": "0x255d",
                "Name": "Box Drawings Double Up And Left"
            },
            {
                "Unicode": "0x2580",
                "Name": "Upper Half Block"
            },
            {
                "Unicode": "0x2584",
                "Name": "Lower Half Block"
            },
            {
                "Unicode": "0x2588",
                "Name": "Full Block"
            },
            {
                "Unicode": "0x2591",
                "Name": "Light Shade"
            },
            {
                "Unicode": "0x2592",
                "Name": "Medium Shade"
            },
            {
                "Unicode": "0x2593",
                "Name": "Dark Shade"
            },
            {
                "Unicode": "0x25ac",
                "Name": "Black Rectangle"
            },
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2010",
                "Name": "Hyphen"
            },
            {
                "Unicode": "0x2011",
                "Name": "Non-Breaking Hyphen"
            },
            {
                "Unicode": "0x2194",
                "Name": "Left Right Arrow"
            },
            {
                "Unicode": "0x2212",
                "Name": "Minus Sign"
            },
            {
                "Unicode": "0x2502",
                "Name": "Box Drawings Light Vertical"
            },
            {
                "Unicode": "0x250c",
                "Name": "Box Drawings Light Down And Right"
            },
            {
                "Unicode": "0x2518",
                "Name": "Box Drawings Light Up And Left"
            },
            {
                "Unicode": "0x2554",
                "Name": "Box Drawings Double Down And Right"
            },
            {
                "Unicode": "0x255d",
                "Name": "Box Drawings Double Up And Left"
            },
            {
                "Unicode": "0x2580",
                "Name": "Upper Half Block"
            },
            {
                "Unicode": "0x2584",
                "Name": "Lower Half Block"
            },
            {
                "Unicode": "0x2588",
                "Name": "Full Block"
            },
            {
                "Unicode": "0x2591",
                "Name": "Light Shade"
            },
            {
                "Unicode": "0x2592",
                "Name": "Medium Shade"
            },
            {
                "Unicode": "0x2593",
                "Name": "Dark Shade"
            },
            {
                "Unicode": "0x25ac",
                "Name": "Black Rectangle"
            },
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0d",
                "Name": "Fullwidth Hyphen-Minus"
            }
        ]
    },
    "0x002f": {
        "windows-1250": [
            {
                "Unicode": "0x2044",
                "Name": "Fraction Slash"
            },
            {
                "Unicode": "0x2215",
                "Name": "Division Slash"
            },
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2044",
                "Name": "Fraction Slash"
            },
            {
                "Unicode": "0x2215",
                "Name": "Division Slash"
            },
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x00b4",
                "Name": "Acute Accent"
            },
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2044",
                "Name": "Fraction Slash"
            },
            {
                "Unicode": "0x2215",
                "Name": "Division Slash"
            },
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0f",
                "Name": "Fullwidth Solidus"
            }
        ]
    },
    "0x005a": {
        "windows-1250": [
            {
                "Unicode": "0x2124",
                "Name": "Double-Struck Capital Z"
            },
            {
                "Unicode": "0x2128",
                "Name": "Black-Letter Capital Z"
            },
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x0179",
                "Name": "Latin Capital Letter Z With Acute"
            },
            {
                "Unicode": "0x017b",
                "Name": "Latin Capital Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017d",
                "Name": "Latin Capital Letter Z With Caron"
            },
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x0179",
                "Name": "Latin Capital Letter Z With Acute"
            },
            {
                "Unicode": "0x017b",
                "Name": "Latin Capital Letter Z With Dot Above"
            },
            {
                "Unicode": "0x2124",
                "Name": "Double-Struck Capital Z"
            },
            {
                "Unicode": "0x2128",
                "Name": "Black-Letter Capital Z"
            },
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x0179",
                "Name": "Latin Capital Letter Z With Acute"
            },
            {
                "Unicode": "0x017b",
                "Name": "Latin Capital Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017d",
                "Name": "Latin Capital Letter Z With Caron"
            },
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x0179",
                "Name": "Latin Capital Letter Z With Acute"
            },
            {
                "Unicode": "0x017b",
                "Name": "Latin Capital Letter Z With Dot Above"
            },
            {
                "Unicode": "0x017d",
                "Name": "Latin Capital Letter Z With Caron"
            },
            {
                "Unicode": "0x2124",
                "Name": "Double-Struck Capital Z"
            },
            {
                "Unicode": "0x2128",
                "Name": "Black-Letter Capital Z"
            },
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3a",
                "Name": "Fullwidth Latin Capital Letter Z"
            }
        ]
    },
    "0x004d": {
        "windows-1250": [
            {
                "Unicode": "0x2133",
                "Name": "Script Capital M"
            },
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2133",
                "Name": "Script Capital M"
            },
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2133",
                "Name": "Script Capital M"
            },
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff2d",
                "Name": "Fullwidth Latin Capital Letter M"
            }
        ]
    },
    "0x005c": {
        "windows-1250": [
            {
                "Unicode": "0x2216",
                "Name": "Set Minus"
            },
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2216",
                "Name": "Set Minus"
            },
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2216",
                "Name": "Set Minus"
            },
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3c",
                "Name": "Fullwidth Reverse Solidus"
            }
        ]
    },
    "0x002a": {
        "windows-1250": [
            {
                "Unicode": "0x2217",
                "Name": "Asterisk Operator"
            },
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2217",
                "Name": "Asterisk Operator"
            },
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2217",
                "Name": "Asterisk Operator"
            },
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0a",
                "Name": "Fullwidth Asterisk"
            }
        ]
    },
    "0x003c": {
        "windows-1250": [
            {
                "Unicode": "0x2329",
                "Name": "Left-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x25c4",
                "Name": "Black Left-Pointing Pointer"
            },
            {
                "Unicode": "0x3008",
                "Name": "Left Angle Bracket"
            },
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2190",
                "Name": "Leftwards Arrow"
            },
            {
                "Unicode": "0x25c4",
                "Name": "Black Left-Pointing Pointer"
            },
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2329",
                "Name": "Left-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x3008",
                "Name": "Left Angle Bracket"
            },
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2190",
                "Name": "Leftwards Arrow"
            },
            {
                "Unicode": "0x25c4",
                "Name": "Black Left-Pointing Pointer"
            },
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2329",
                "Name": "Left-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x25c4",
                "Name": "Black Left-Pointing Pointer"
            },
            {
                "Unicode": "0x3008",
                "Name": "Left Angle Bracket"
            },
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1c",
                "Name": "Fullwidth Less-Than Sign"
            }
        ]
    },
    "0x003e": {
        "windows-1250": [
            {
                "Unicode": "0x232a",
                "Name": "Right-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x25ba",
                "Name": "Black Right-Pointing Pointer"
            },
            {
                "Unicode": "0x2642",
                "Name": "Male Sign"
            },
            {
                "Unicode": "0x3009",
                "Name": "Right Angle Bracket"
            },
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2192",
                "Name": "Rightwards Arrow"
            },
            {
                "Unicode": "0x25ba",
                "Name": "Black Right-Pointing Pointer"
            },
            {
                "Unicode": "0x2642",
                "Name": "Male Sign"
            },
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x232a",
                "Name": "Right-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x3009",
                "Name": "Right Angle Bracket"
            },
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2192",
                "Name": "Rightwards Arrow"
            },
            {
                "Unicode": "0x25ba",
                "Name": "Black Right-Pointing Pointer"
            },
            {
                "Unicode": "0x2642",
                "Name": "Male Sign"
            },
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x232a",
                "Name": "Right-Pointing Angle Bracket"
            },
            {
                "Unicode": "0x25ba",
                "Name": "Black Right-Pointing Pointer"
            },
            {
                "Unicode": "0x2642",
                "Name": "Male Sign"
            },
            {
                "Unicode": "0x3009",
                "Name": "Right Angle Bracket"
            },
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1e",
                "Name": "Fullwidth Greater-Than Sign"
            }
        ]
    },
    "0x002b": {
        "windows-1250": [
            {
                "Unicode": "0x251c",
                "Name": "Box Drawings Light Vertical And Right"
            },
            {
                "Unicode": "0x2524",
                "Name": "Box Drawings Light Vertical And Left"
            },
            {
                "Unicode": "0x2534",
                "Name": "Box Drawings Light Up And Horizontal"
            },
            {
                "Unicode": "0x253c",
                "Name": "Box Drawings Light Vertical And Horizontal"
            },
            {
                "Unicode": "0x256c",
                "Name": "Box Drawings Double Vertical And Horizontal"
            },
            {
                "Unicode": "0x2640",
                "Name": "Female Sign"
            },
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x251c",
                "Name": "Box Drawings Light Vertical And Right"
            },
            {
                "Unicode": "0x2524",
                "Name": "Box Drawings Light Vertical And Left"
            },
            {
                "Unicode": "0x2534",
                "Name": "Box Drawings Light Up And Horizontal"
            },
            {
                "Unicode": "0x253c",
                "Name": "Box Drawings Light Vertical And Horizontal"
            },
            {
                "Unicode": "0x256a",
                "Name": "Box Drawings Vertical Single And Horizontal Double"
            },
            {
                "Unicode": "0x256b",
                "Name": "Box Drawings Vertical Double And Horizontal Single"
            },
            {
                "Unicode": "0x256c",
                "Name": "Box Drawings Double Vertical And Horizontal"
            },
            {
                "Unicode": "0x2640",
                "Name": "Female Sign"
            },
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x250c",
                "Name": "Box Drawings Light Down And Right"
            },
            {
                "Unicode": "0x2510",
                "Name": "Box Drawings Light Down And Left"
            },
            {
                "Unicode": "0x2514",
                "Name": "Box Drawings Light Up And Right"
            },
            {
                "Unicode": "0x2518",
                "Name": "Box Drawings Light Up And Left"
            },
            {
                "Unicode": "0x251c",
                "Name": "Box Drawings Light Vertical And Right"
            },
            {
                "Unicode": "0x253c",
                "Name": "Box Drawings Light Vertical And Horizontal"
            },
            {
                "Unicode": "0x2552",
                "Name": "Box Drawings Down Single And Right Double"
            },
            {
                "Unicode": "0x2553",
                "Name": "Box Drawings Down Double And Right Single"
            },
            {
                "Unicode": "0x2554",
                "Name": "Box Drawings Double Down And Right"
            },
            {
                "Unicode": "0x2555",
                "Name": "Box Drawings Down Single And Left Double"
            },
            {
                "Unicode": "0x2556",
                "Name": "Box Drawings Down Double And Left Single"
            },
            {
                "Unicode": "0x2557",
                "Name": "Box Drawings Double Down And Left"
            },
            {
                "Unicode": "0x2558",
                "Name": "Box Drawings Up Single And Right Double"
            },
            {
                "Unicode": "0x2559",
                "Name": "Box Drawings Up Double And Right Single"
            },
            {
                "Unicode": "0x255a",
                "Name": "Box Drawings Double Up And Right"
            },
            {
                "Unicode": "0x255b",
                "Name": "Box Drawings Up Single And Left Double"
            },
            {
                "Unicode": "0x255c",
                "Name": "Box Drawings Up Double And Left Single"
            },
            {
                "Unicode": "0x255d",
                "Name": "Box Drawings Double Up And Left"
            },
            {
                "Unicode": "0x256a",
                "Name": "Box Drawings Vertical Single And Horizontal Double"
            },
            {
                "Unicode": "0x256b",
                "Name": "Box Drawings Vertical Double And Horizontal Single"
            },
            {
                "Unicode": "0x256c",
                "Name": "Box Drawings Double Vertical And Horizontal"
            },
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x251c",
                "Name": "Box Drawings Light Vertical And Right"
            },
            {
                "Unicode": "0x2524",
                "Name": "Box Drawings Light Vertical And Left"
            },
            {
                "Unicode": "0x2534",
                "Name": "Box Drawings Light Up And Horizontal"
            },
            {
                "Unicode": "0x253c",
                "Name": "Box Drawings Light Vertical And Horizontal"
            },
            {
                "Unicode": "0x256c",
                "Name": "Box Drawings Double Vertical And Horizontal"
            },
            {
                "Unicode": "0x2640",
                "Name": "Female Sign"
            },
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x251c",
                "Name": "Box Drawings Light Vertical And Right"
            },
            {
                "Unicode": "0x2524",
                "Name": "Box Drawings Light Vertical And Left"
            },
            {
                "Unicode": "0x2534",
                "Name": "Box Drawings Light Up And Horizontal"
            },
            {
                "Unicode": "0x253c",
                "Name": "Box Drawings Light Vertical And Horizontal"
            },
            {
                "Unicode": "0x256c",
                "Name": "Box Drawings Double Vertical And Horizontal"
            },
            {
                "Unicode": "0x2640",
                "Name": "Female Sign"
            },
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0b",
                "Name": "Fullwidth Plus Sign"
            }
        ]
    },
    "0x003d": {
        "windows-1250": [
            {
                "Unicode": "0x2550",
                "Name": "Box Drawings Double Horizontal"
            },
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0x2550",
                "Name": "Box Drawings Double Horizontal"
            },
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x2017",
                "Name": "Double Low Line"
            },
            {
                "Unicode": "0x2261",
                "Name": "Identical To"
            },
            {
                "Unicode": "0x2264",
                "Name": "Less-Than Or Equal To"
            },
            {
                "Unicode": "0x2265",
                "Name": "Greater-Than Or Equal To"
            },
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0x2550",
                "Name": "Box Drawings Double Horizontal"
            },
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x2550",
                "Name": "Box Drawings Double Horizontal"
            },
            {
                "Unicode": "0x301b",
                "Name": "Right White Square Bracket"
            },
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff1d",
                "Name": "Fullwidth Equals Sign"
            }
        ]
    },
    "0x005b": {
        "windows-1250": [
            {
                "Unicode": "0x301a",
                "Name": "Left White Square Bracket"
            },
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x301a",
                "Name": "Left White Square Bracket"
            },
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0x301a",
                "Name": "Left White Square Bracket"
            },
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3b",
                "Name": "Fullwidth Left Square Bracket"
            }
        ]
    },
    "0x005d": {
        "windows-1250": [
            {
                "Unicode": "0x301b",
                "Name": "Right White Square Bracket"
            },
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0x301b",
                "Name": "Right White Square Bracket"
            },
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff3d",
                "Name": "Fullwidth Right Square Bracket"
            }
        ]
    },
    "0x002c": {
        "windows-1250": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0c",
                "Name": "Fullwidth Comma"
            }
        ]
    },
    "0x002e": {
        "windows-1250": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff0e",
                "Name": "Fullwidth Full Stop"
            }
        ]
    },
    "0x006d": {
        "windows-1250": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff4d",
                "Name": "Fullwidth Latin Small Letter M"
            }
        ]
    },
    "0x007b": {
        "windows-1250": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff5b",
                "Name": "Fullwidth Left Curly Bracket"
            }
        ]
    },
    "0x007d": {
        "windows-1250": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1251": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1252": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1253": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1254": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1255": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1256": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1257": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-1258": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ],
        "windows-874": [
            {
                "Unicode": "0xff5d",
                "Name": "Fullwidth Right Curly Bracket"
            }
        ]
    },
    "0x001b": {
        "windows-874": [
            {
                "Unicode": "0x2190",
                "Name": "Leftwards Arrow"
            }
        ]
    },
    "0x001a": {
        "windows-874": [
            {
                "Unicode": "0x2192",
                "Name": "Rightwards Arrow"
            }
        ]
    },
    "0x001d": {
        "windows-874": [
            {
                "Unicode": "0x2194",
                "Name": "Left Right Arrow"
            }
        ]
    },
    "0x001c": {
        "windows-874": [
            {
                "Unicode": "0x221f",
                "Name": "Right Angle"
            }
        ]
    },
    "0x007f": {
        "windows-874": [
            {
                "Unicode": "0x2302",
                "Name": "House"
            }
        ]
    },
    "0x001e": {
        "windows-874": [
            {
                "Unicode": "0x25b2",
                "Name": "Black Up-Pointing Triangle"
            }
        ]
    },
    "0x001f": {
        "windows-874": [
            {
                "Unicode": "0x25bc",
                "Name": "Black Down-Pointing Triangle"
            }
        ]
    },
    "0x000a": {
        "windows-874": [
            {
                "Unicode": "0x25d9",
                "Name": "Inverse White Circle"
            }
        ]
    },
    "0x000f": {
        "windows-874": [
            {
                "Unicode": "0x263c",
                "Name": "White Sun With Rays"
            }
        ]
    },
    "0x000c": {
        "windows-874": [
            {
                "Unicode": "0x2640",
                "Name": "Female Sign"
            }
        ]
    },
    "0x000b": {
        "windows-874": [
            {
                "Unicode": "0x2642",
                "Name": "Male Sign"
            }
        ]
    },
    "0x000d": {
        "windows-874": [
            {
                "Unicode": "0x266a",
                "Name": "Eighth Note"
            }
        ]
    },
    "0x000e": {
        "windows-874": [
            {
                "Unicode": "0x266b",
                "Name": "Beamed Eighth Notes"
            }
        ]
    },
    "0x0000": {
        "GSM0338": [
            {
                "Unicode": "0x0040",
                "Name": "#"
            }
        ]
    }
}

BESTFIT_SUBSTITUTIONS_BY_CHARSET = {}
for asc, substitutions in BESTFIT_SUBSTITUTIONS.items():
    asc = int(asc,16)
    for charset, substitution in substitutions.items():
        if charset not in BESTFIT_SUBSTITUTIONS_BY_CHARSET:
            BESTFIT_SUBSTITUTIONS_BY_CHARSET[charset] = {}
        if asc not in BESTFIT_SUBSTITUTIONS_BY_CHARSET[charset]:
            BESTFIT_SUBSTITUTIONS_BY_CHARSET[charset][asc] = []
        BESTFIT_SUBSTITUTIONS_BY_CHARSET[charset][asc].extend(substitution)