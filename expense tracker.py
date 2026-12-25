def expense_tracker(exp):
    if not exp:
        print("no items")
        return
    total_item=0
    item_cost=0
    expensive_item=0
    affordable_item=0
    maximum=exp[0][1]
    minimum=exp[0][1]
    limit=5000
    
    for item,cost in exp:
        total_item+=1
        item_cost+=cost
        if maximum<cost:
                maximum=cost
               
        if minimum>cost:
            minimum=cost  
        if cost>=1000:
            print("more expensive",item,cost)
            expensive_item+=1
               
        else:
           print("affordable item",item,cost)
           affordable_item+=1
    
                
    print("total item:-",total_item)
    print("total cost:-",item_cost)
    print("expensive items:-",expensive_item)
    print("affordable items:-",affordable_item)  
    print("maximmum amount:-",maximum)
    print("minimum amount:-",minimum)
    if limit<item_cost:
                    overlimit=limit-item_cost
                    print("itemlimit is over extra money needed:-",overlimit)     
                    
    else:
                withlimit=limit-item_cost
                print("item's cost with limit remaining money:-",withlimit)
  
                   
         
expense_tracker(exp=[(" flower pot",1034),
("stage",2356),("clothes",347),("stage decoration",2345)])           
expense_tracker(exp=[])                


















