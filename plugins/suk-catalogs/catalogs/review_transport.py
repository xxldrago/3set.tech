"""Compact QA transport; original IDs and strict checks remain host-owned."""
import copy
from . import contracts as c


def packet(value):
    result=copy.deepcopy(value)
    numbers={row['id']:i for i,row in enumerate(value['semantics'],1)}
    result['semantics']=[{**{k:v for k,v in row.items() if k!='id'},'row':numbers[row['id']]}
                         for row in value['semantics']]
    result['plan']['placements']=[{**{k:v for k,v in row.items() if k!='id'},'row':numbers[row['id']]}
                                  for row in value['plan']['placements']]
    if value.get('literal_audit'):result['literal_audit']=_literal_packet(value['literal_audit'],numbers)
    return result


def _literal_packet(proof,numbers):
    return {**proof,'rows':[{'row':numbers[row['id']],**{k:row[k] for k in ('count','minimum','status','quote')}}
                           for row in proof['rows'] if row['id'] in numbers]}


def expand(value,semantics):
    if 'semantic_groups' not in value:return value
    c.require('semantics' not in value,'ambiguous_review_semantics')
    groups=value['semantic_groups']
    c.require(isinstance(groups,list),'semantic_groups_type')
    result=copy.deepcopy(value);result.pop('semantic_groups');result['semantics']=[]
    for group in groups:
        c.require(isinstance(group,dict) and isinstance(group.get('rows'),list) and bool(group['rows']),'semantic_group_rows')
        for number in group['rows']:
            c.require(isinstance(number,int) and not isinstance(number,bool) and 1<=number<=len(semantics),'unknown_semantic_row')
            result['semantics'].append({'id':semantics[number-1]['id'],'status':group['status'],'quote':group.get('quote','')})
    return result
